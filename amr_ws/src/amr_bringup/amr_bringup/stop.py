#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Joy
from std_msgs.msg import String, Bool
import subprocess
import psutil
import os
import signal
import threading
import time

class LaunchControllerNode(Node):
    """
    A ROS2 node that monitors joystick input to:
    1. Launch robot.launch.py when A button is pressed
    2. Launch bringup2.launch.py when X button is pressed
    3. Kill specified launch files when B button is pressed
    """
    
    def __init__(self):
        super().__init__('launch_controller_node')
        
        # Parameters (can be changed via ROS2 params)
        self.declare_parameter('kill_button_index', 1)         # Button B is typically index 1
        self.declare_parameter('launch_button_index', 2)       # Button X is typically index 2
        self.declare_parameter('status_button_index', 3)       # Button Y is typically index 3
        self.declare_parameter('robot_button_index', 0)        # Button A is typically index 0
        self.declare_parameter('joy_topic', '/joy')
        
        # Kill parameters
        self.declare_parameter('kill_files', ['bringup1.launch.py'])
        self.declare_parameter('kill_package', 'amr_navigation')
        
        # Launch parameters
        self.declare_parameter('launch_file', 'bringup2.launch.py')
        self.declare_parameter('launch_package', 'amr_bringup')
        
        # Robot launch parameters (A button)
        self.declare_parameter('robot_launch_file', 'robot.launch.py')
        self.declare_parameter('robot_launch_package', 'amr_bringup')
        
        self.declare_parameter('cool_down_seconds', 2.0)       # Cooldown to prevent multiple triggers
        self.declare_parameter('status_check_interval', 10.0)  # Interval in seconds to check status
        
        # Get parameters
        self.kill_button_index = self.get_parameter('kill_button_index').value
        self.launch_button_index = self.get_parameter('launch_button_index').value
        self.status_button_index = self.get_parameter('status_button_index').value
        self.robot_button_index = self.get_parameter('robot_button_index').value
        self.joy_topic = self.get_parameter('joy_topic').value
        
        self.kill_files = self.get_parameter('kill_files').value
        self.kill_package = self.get_parameter('kill_package').value
        
        self.launch_file = self.get_parameter('launch_file').value
        self.launch_package = self.get_parameter('launch_package').value
        
        self.robot_launch_file = self.get_parameter('robot_launch_file').value
        self.robot_launch_package = self.get_parameter('robot_launch_package').value
        
        self.cool_down_seconds = self.get_parameter('cool_down_seconds').value
        self.status_check_interval = self.get_parameter('status_check_interval').value
        
        # State tracking
        self.last_press_time = self.get_clock().now()
        self.operation_in_progress = False
        self.launch_process = None
        self.launch_pid = None
        self.is_running = False
        
        # Robot launch tracking
        self.robot_launch_process = None
        self.robot_launch_pid = None
        self.robot_is_running = False
        
        # Subscribers
        self.joy_subscription = self.create_subscription(
            Joy,
            self.joy_topic,
            self.joy_callback,
            10)
        
        # Create a timer for periodic status checking
        self.status_timer = self.create_timer(
            self.status_check_interval, 
            self.check_process_status
        )
        
        self.get_logger().info('Launch Controller Node initialized.')
        self.get_logger().info(f'Button A (index: {self.robot_button_index}): Launch {self.robot_launch_file}')
        self.get_logger().info(f'Button B (index: {self.kill_button_index}): Kill {", ".join(self.kill_files)}')
        self.get_logger().info(f'Button X (index: {self.launch_button_index}): Launch {self.launch_file}')
        self.get_logger().info(f'Button Y (index: {self.status_button_index}): Show status')
    
    def joy_callback(self, msg):
        """Process incoming joystick messages."""
        # Check cooldown period first
        current_time = self.get_clock().now()
        time_diff = (current_time - self.last_press_time).nanoseconds / 1e9
        
        if time_diff < self.cool_down_seconds or self.operation_in_progress:
            return
        
        # Check if button A (robot launch) is pressed
        if len(msg.buttons) > self.robot_button_index and msg.buttons[self.robot_button_index] == 1:
            self.last_press_time = current_time
            self.launch_robot()
        
        # Check if button B (kill) is pressed
        elif len(msg.buttons) > self.kill_button_index and msg.buttons[self.kill_button_index] == 1:
            self.last_press_time = current_time
            self.kill_launch_files()
            
        # Check if button X (launch) is pressed
        elif len(msg.buttons) > self.launch_button_index and msg.buttons[self.launch_button_index] == 1:
            self.last_press_time = current_time
            self.start_launch_file()
            
        # Check if button Y (status) is pressed
        elif len(msg.buttons) > self.status_button_index and msg.buttons[self.status_button_index] == 1:
            self.last_press_time = current_time
            self.report_status()
            
    def launch_robot(self):
        """Launch the robot launch file."""
        # First check if already running
        if self.robot_is_running:
            self.get_logger().warn(f'{self.robot_launch_file} is already running.')
            self.operation_in_progress = False
            return
            
        self.operation_in_progress = True
        self.get_logger().warn(f'Button A pressed. Launching {self.robot_launch_file}...')
        
        try:
            # Create a new thread to launch the file (to avoid blocking the main thread)
            launch_thread = threading.Thread(
                target=self._launch_robot_thread,
                daemon=True
            )
            launch_thread.start()
            
            self.get_logger().info(f'Launch command issued for {self.robot_launch_package}/{self.robot_launch_file}')
            
        except Exception as e:
            self.get_logger().error(f'Error while trying to launch robot file: {str(e)}')
            self.operation_in_progress = False
    
    def _launch_robot_thread(self):
        """Thread function to launch the robot file."""
        try:
            # Use subprocess to launch the file
            cmd = ['ros2', 'launch', self.robot_launch_package, self.robot_launch_file]
            self.get_logger().info(f'Executing command: {" ".join(cmd)}')
            
            # Launch the process without capturing output, allowing it to run in background
            self.robot_launch_process = subprocess.Popen(
                cmd, 
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            self.robot_launch_pid = self.robot_launch_process.pid
            self.robot_is_running = True
            self.get_logger().info(f'Robot launch process started with PID: {self.robot_launch_pid}')
            
        except Exception as e:
            self.get_logger().error(f'Robot launch thread error: {str(e)}')
            self.robot_is_running = False
        
        finally:
            self.operation_in_progress = False
    
    def start_launch_file(self):
        """Launch the specified launch file."""
        # First check if already running
        if self.is_running:
            self.get_logger().warn(f'{self.launch_file} is already running.')
            self.operation_in_progress = False
            return
            
        self.operation_in_progress = True
        self.get_logger().warn(f'Button X pressed. Launching {self.launch_file}...')
        
        try:
            # Create a new thread to launch the file (to avoid blocking the main thread)
            launch_thread = threading.Thread(
                target=self._launch_file_thread,
                daemon=True
            )
            launch_thread.start()
            
            self.get_logger().info(f'Launch command issued for {self.launch_package}/{self.launch_file}')
            
        except Exception as e:
            self.get_logger().error(f'Error while trying to launch file: {str(e)}')
            self.operation_in_progress = False
    
    def _launch_file_thread(self):
        """Thread function to launch the file."""
        try:
            # Use subprocess to launch the file
            cmd = ['ros2', 'launch', self.launch_package, self.launch_file]
            self.get_logger().info(f'Executing command: {" ".join(cmd)}')
            
            # Launch the process without capturing output, allowing it to run in background
            self.launch_process = subprocess.Popen(
                cmd, 
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            self.launch_pid = self.launch_process.pid
            self.is_running = True
            self.get_logger().info(f'Launch process started with PID: {self.launch_pid}')
            
        except Exception as e:
            self.get_logger().error(f'Launch thread error: {str(e)}')
            self.is_running = False
        
        finally:
            self.operation_in_progress = False
    
    def kill_launch_files(self):
        """Find and kill the specified launch files."""
        self.operation_in_progress = True
        self.get_logger().warn(f'Button B pressed. Attempting to kill launch files...')
        
        # Kill any running navigation launch file
        all_killed = True
        for launch_file in self.kill_files:
            self.get_logger().info(f'Attempting to kill {launch_file}...')
            if not self._kill_specific_launch_file(launch_file):
                all_killed = False
        
        # Also attempt to kill our own launch if it's running
        if self.is_running:
            self.get_logger().info(f'Also killing {self.launch_file}')
            self._kill_tracked_process()
        
        # Also attempt to kill robot launch if it's running
        if self.robot_is_running:
            self.get_logger().info(f'Also killing {self.robot_launch_file}')
            self._kill_robot_process()
            
        self.operation_in_progress = False
        self.get_logger().info('Kill operation completed.')
    
    def _kill_specific_launch_file(self, launch_file):
        """Kill a specific launch file. Returns True if killed, False otherwise."""
        try:
            # Find processes with 'ros2 launch' and the launch file name
            killed = False
            
            for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
                try:
                    cmdline = proc.info['cmdline']
                    if cmdline and 'ros2' in cmdline and 'launch' in cmdline and launch_file in cmdline:
                        pid = proc.info['pid']
                        self.get_logger().info(f'Found launch process with PID {pid}. Terminating...')
                        
                        # Kill the process and its children
                        parent = psutil.Process(pid)
                        children = parent.children(recursive=True)
                        
                        # Terminate children first
                        for child in children:
                            try:
                                child.terminate()
                            except (psutil.NoSuchProcess, psutil.AccessDenied):
                                pass
                        
                        # Then terminate parent
                        parent.terminate()
                        
                        # Wait for processes to terminate
                        gone, alive = psutil.wait_procs(children + [parent], timeout=3)
                        
                        # Force kill any remaining processes
                        for p in alive:
                            try:
                                p.kill()
                            except (psutil.NoSuchProcess, psutil.AccessDenied):
                                pass
                        
                        killed = True
                        self.get_logger().info(f'Successfully terminated launch file {launch_file}')
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    pass
            
            # If no process was found with the direct approach, try using pkill as fallback
            if not killed:
                self.get_logger().info(f'No direct process found for {launch_file}. Trying pkill approach...')
                subprocess.run(['pkill', '-f', launch_file])
                self.get_logger().info(f'pkill command executed for {launch_file}')
                # Don't assume it worked - check if it exists
                time.sleep(0.5)  # Give pkill a moment to work
                exists = False
                for proc in psutil.process_iter(['pid', 'cmdline']):
                    try:
                        cmdline = proc.info['cmdline']
                        if cmdline and 'ros2' in cmdline and 'launch' in cmdline and launch_file in cmdline:
                            exists = True
                            break
                    except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                        pass
                
                killed = not exists
                if killed:
                    self.get_logger().info(f'Successfully killed {launch_file} with pkill')
                else:
                    self.get_logger().warn(f'Failed to kill {launch_file} - still running after pkill')
            
            return killed
                
        except Exception as e:
            self.get_logger().error(f'Error while trying to kill {launch_file}: {str(e)}')
            return False
    
    def _kill_tracked_process(self):
        """Kill our tracked bringup process."""
        if not self.is_running or self.launch_pid is None:
            return False
            
        try:
            parent = psutil.Process(self.launch_pid)
            if parent.is_running():
                self.get_logger().info(f'Killing launch process with PID {self.launch_pid}')
                children = parent.children(recursive=True)
                
                # Terminate children first
                for child in children:
                    try:
                        child.terminate()
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        pass
                
                # Then terminate parent
                parent.terminate()
                
                # Wait for processes to terminate
                gone, alive = psutil.wait_procs(children + [parent], timeout=3)
                
                # Force kill any remaining processes
                for p in alive:
                    try:
                        p.kill()
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        pass
                
                self.is_running = False
                self.launch_pid = None
                return True
                
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            self.get_logger().info(f'Process with PID {self.launch_pid} no longer exists')
            self.is_running = False
            self.launch_pid = None
            
        except Exception as e:
            self.get_logger().error(f'Error killing tracked process: {str(e)}')
            
        return False
    
    def _kill_robot_process(self):
        """Kill our tracked robot process."""
        if not self.robot_is_running or self.robot_launch_pid is None:
            return False
            
        try:
            parent = psutil.Process(self.robot_launch_pid)
            if parent.is_running():
                self.get_logger().info(f'Killing robot launch process with PID {self.robot_launch_pid}')
                children = parent.children(recursive=True)
                
                # Terminate children first
                for child in children:
                    try:
                        child.terminate()
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        pass
                
                # Then terminate parent
                parent.terminate()
                
                # Wait for processes to terminate
                gone, alive = psutil.wait_procs(children + [parent], timeout=3)
                
                # Force kill any remaining processes
                for p in alive:
                    try:
                        p.kill()
                    except (psutil.NoSuchProcess, psutil.AccessDenied):
                        pass
                
                self.robot_is_running = False
                self.robot_launch_pid = None
                return True
                
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            self.get_logger().info(f'Robot process with PID {self.robot_launch_pid} no longer exists')
            self.robot_is_running = False
            self.robot_launch_pid = None
            
        except Exception as e:
            self.get_logger().error(f'Error killing robot process: {str(e)}')
            
        return False
    
    def check_process_status(self):
        """Periodically check if our tracked processes are still running."""
        # Check bringup launch process status
        if self.is_running and self.launch_pid is not None:
            try:
                # Check if process still exists
                proc = psutil.Process(self.launch_pid)
                if not proc.is_running():
                    self.get_logger().info(f'Launch process with PID {self.launch_pid} is no longer running.')
                    self.is_running = False
                    self.launch_pid = None
            except psutil.NoSuchProcess:
                self.get_logger().info(f'Launch process with PID {self.launch_pid} no longer exists.')
                self.is_running = False
                self.launch_pid = None
            except Exception as e:
                self.get_logger().error(f'Error checking process status: {str(e)}')
        
        # Check robot launch process status
        if self.robot_is_running and self.robot_launch_pid is not None:
            try:
                # Check if process still exists
                proc = psutil.Process(self.robot_launch_pid)
                if not proc.is_running():
                    self.get_logger().info(f'Robot launch process with PID {self.robot_launch_pid} is no longer running.')
                    self.robot_is_running = False
                    self.robot_launch_pid = None
            except psutil.NoSuchProcess:
                self.get_logger().info(f'Robot launch process with PID {self.robot_launch_pid} no longer exists.')
                self.robot_is_running = False
                self.robot_launch_pid = None
            except Exception as e:
                self.get_logger().error(f'Error checking robot process status: {str(e)}')
    
    def check_if_running(self, launch_file):
        """Check if a specific launch file is running."""
        for proc in psutil.process_iter(['pid', 'cmdline']):
            try:
                cmdline = proc.info['cmdline']
                if cmdline and 'ros2' in cmdline and 'launch' in cmdline and launch_file in cmdline:
                    return True
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass
        return False
    
    def report_status(self):
        """Report the current status of launch files."""
        # Update our own status
        self.check_process_status()
        
        # Report our status
        self.get_logger().info("=== LAUNCH FILES STATUS ===")
        
        # Check robot launch file status
        if self.robot_is_running:
            self.get_logger().info(f'{self.robot_launch_file} is RUNNING (PID: {self.robot_launch_pid})')
            
            # Get additional details about the process
            try:
                proc = psutil.Process(self.robot_launch_pid)
                runtime = time.time() - proc.create_time()
                memory_mb = proc.memory_info().rss / (1024 * 1024)
                cpu_percent = proc.cpu_percent(interval=0.1)
                
                self.get_logger().info(f'Robot runtime: {runtime:.2f} seconds')
                self.get_logger().info(f'Robot memory usage: {memory_mb:.2f} MB')
                self.get_logger().info(f'Robot CPU usage: {cpu_percent:.1f}%')
            except Exception as e:
                self.get_logger().error(f'Error getting robot process details: {str(e)}')
        else:
            self.get_logger().info(f'{self.robot_launch_file} is NOT running')
        
        # Check bringup launch file status
        if self.is_running:
            self.get_logger().info(f'{self.launch_file} is RUNNING (PID: {self.launch_pid})')
            
            # Get additional details about the process
            try:
                proc = psutil.Process(self.launch_pid)
                runtime = time.time() - proc.create_time()
                memory_mb = proc.memory_info().rss / (1024 * 1024)
                cpu_percent = proc.cpu_percent(interval=0.1)
                
                self.get_logger().info(f'Bringup runtime: {runtime:.2f} seconds')
                self.get_logger().info(f'Bringup memory usage: {memory_mb:.2f} MB')
                self.get_logger().info(f'Bringup CPU usage: {cpu_percent:.1f}%')
            except Exception as e:
                self.get_logger().error(f'Error getting bringup process details: {str(e)}')
        else:
            self.get_logger().info(f'{self.launch_file} is NOT running')
        
        # Check kill targets status
        for launch_file in self.kill_files:
            is_running = self.check_if_running(launch_file)
            if is_running:
                self.get_logger().info(f'{launch_file} is RUNNING')
            else:
                self.get_logger().info(f'{launch_file} is NOT running')
        
        # Show active ROS2 nodes
        try:
            result = subprocess.run(['ros2', 'node', 'list'], capture_output=True, text=True)
            if result.returncode == 0:
                nodes = result.stdout.strip().split('\n')
                if nodes and nodes[0]:  # Check if nodes list is not empty
                    self.get_logger().info(f'Active ROS2 nodes: {len(nodes)}')
                    # List first few nodes if there are many
                    if len(nodes) > 0:
                        num_to_show = min(5, len(nodes))
                        self.get_logger().info(f'First {num_to_show} nodes:')
                        for i in range(num_to_show):
                            self.get_logger().info(f'  - {nodes[i]}')
                        if len(nodes) > num_to_show:
                            self.get_logger().info(f'  ... and {len(nodes) - num_to_show} more')
                else:
                    self.get_logger().info('No active ROS2 nodes found.')
        except Exception as e:
            self.get_logger().error(f'Error getting ROS2 nodes: {str(e)}')
        
        self.get_logger().info("==========================")

def main(args=None):
    rclpy.init(args=args)
    
    launch_controller_node = LaunchControllerNode()
    
    try:
        rclpy.spin(launch_controller_node)
    except KeyboardInterrupt:
        pass
    finally:
        # Clean up
        if launch_controller_node.is_running and launch_controller_node.launch_pid is not None:
            try:
                # Try to terminate the launch process when the node is shutting down
                launch_controller_node._kill_tracked_process()
            except Exception as e:
                launch_controller_node.get_logger().error(f'Error during cleanup: {str(e)}')
        
        if launch_controller_node.robot_is_running and launch_controller_node.robot_launch_pid is not None:
            try:
                # Try to terminate the robot launch process when the node is shutting down
                launch_controller_node._kill_robot_process()
            except Exception as e:
                launch_controller_node.get_logger().error(f'Error during robot cleanup: {str(e)}')
        
        launch_controller_node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()