#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy
from nav2_msgs.action import NavigateThroughPoses
from geometry_msgs.msg import PoseStamped, Twist
from std_msgs.msg import String
from rclpy.action import ActionClient
from action_msgs.msg import GoalStatus
import yaml
import os
import subprocess
from gtts import gTTS
import pygame
from ament_index_python.packages import get_package_share_directory

class ContinuousWaypointFollower(Node):
    def __init__(self):
        super().__init__('continuous_waypoint_follower')
        
        # Create action client for navigation through poses
        self._action_client = ActionClient(self, NavigateThroughPoses, 'navigate_through_poses')
        
        # Store goal handle for cancellation
        self._goal_handle = None
        
        # Subscribe to start navigation topic with reliable QoS
        qos_profile = rclpy.qos.QoSProfile(
            reliability=rclpy.qos.ReliabilityPolicy.RELIABLE,
            durability=rclpy.qos.DurabilityPolicy.TRANSIENT_LOCAL,
            depth=10
        )
        self.start_subscription = self.create_subscription(
            String,
            '/start_navigation',
            self.start_callback,
            qos_profile)
        self.get_logger().info('Subscribed to /start_navigation topic with RELIABLE, TRANSIENT_LOCAL QoS')
        
        # Subscribe to stop command
        self.stop_subscription = self.create_subscription(
            String, 
            '/stop_navigation',
            self.stop_callback,
            10)
        self.get_logger().info('Subscribed to /stop_navigation topic')
        
        # Create publisher for velocity commands to stop the robot
        self.cmd_vel_publisher = self.create_publisher(
            Twist,
            '/cmd_vel',
            10)
            
        # Parameter for waypoints file
        self.declare_parameter('waypoints_file', 'waypoint.yaml')
        self.waypoints_file = self.get_parameter('waypoints_file').get_parameter_value().string_value
        
        # Variables to track current state
        self.is_navigating = False
        self.waypoints_dict = {}
        self.waypoints_list = []
        
        # Load waypoints from YAML
        self.load_waypoints()
        
        # Announce that robot is ready
        self.speak_text("Robot is ready to navigate continuously through waypoints")
        self.get_logger().info('Robot is ready. Send "start" to /start_navigation to begin navigation.')
        self.get_logger().info(f'Loaded {len(self.waypoints_list)} waypoints from {self.waypoints_file}')

    def set_volume(self):
        """
        Attempt multiple methods to set volume
        """
        volume_controls = [
            ['amixer', '-q', 'sset', 'Master', '100%'],
            ['amixer', '-q', 'sset', 'PCM', '100%'],
            ['amixer', '-q', 'sset', 'Speaker', '100%']
        ]
        
        for command in volume_controls:
            try:
                subprocess.call(command)
                self.get_logger().info(f"Volume set using: {' '.join(command)}")
                return True
            except Exception as e:
                self.get_logger().info(f"Volume control failed: {e}")
        
        self.get_logger().warn("Could not set volume")
        return False

    def speak_text(self, message):
        """Speak a given text message using gTTS and pygame."""
        try:
            # Set volume to maximum
            self.set_volume()
            
            # Create speech file
            tts = gTTS(text=message, lang='en', slow=False)
            audio_file = "/tmp/speech_output.mp3"
            tts.save(audio_file)
            
            # Initialize pygame
            pygame.mixer.init()
            
            # Play audio at maximum volume
            pygame.mixer.music.load(audio_file)
            pygame.mixer.music.set_volume(1.0)  # Full volume
            pygame.mixer.music.play()
            
            # Wait for audio to finish
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
                
            # Cleanup
            pygame.mixer.quit()
            os.remove(audio_file)
            
            self.get_logger().info(f'Announced: {message}')
            return True
        except Exception as e:
            self.get_logger().error(f'Failed to make announcement: {e}')
            return False

    def load_waypoints(self):
        """Load waypoints from YAML file."""
        try:
            # Try to find the file in the package share directory
            package_share_dir = get_package_share_directory('amr_navigation')
            file_path = os.path.join(package_share_dir, 'config', self.waypoints_file)
            
            # If not found, look for it in the current directory
            if not os.path.exists(file_path):
                file_path = self.waypoints_file
                
            self.get_logger().info(f'Loading waypoints from: {file_path}')
            
            with open(file_path, 'r') as file:
                data = yaml.safe_load(file)
            
            # Store waypoints in ordered list and dictionary
            for i, point in enumerate(data['waypoints']):
                name = point['name']
                pose = self.create_pose_from_waypoint_data(point, name)
                self.waypoints_list.append(pose)
                
                self.waypoints_dict[name] = {
                    'position': point['position'],
                    'orientation': point['orientation'],
                    'text': point.get('text', f"Arrived at {name}"),
                    'index': i
                }
                
                self.get_logger().info(f"Added waypoint #{i}: {name} at ({point['position']['x']}, {point['position']['y']})")
            
            # Store final destination name for announcement
            if len(self.waypoints_list) > 0:
                self.final_destination = data['waypoints'][-1]['name']
                
            return True
            
        except Exception as e:
            self.get_logger().error(f'Failed to load waypoints: {e}')
            return False
    
    def create_pose_from_waypoint_data(self, waypoint_data, name):
        """Create a PoseStamped message from waypoint data."""
        try:
            pose = PoseStamped()
            pose.header.frame_id = 'map'
            pose.header.stamp = self.get_clock().now().to_msg()
            
            pose.pose.position.x = waypoint_data['position']['x']
            pose.pose.position.y = waypoint_data['position']['y']
            pose.pose.position.z = waypoint_data['position'].get('z', 0.0)
            
            pose.pose.orientation.x = waypoint_data['orientation']['x']
            pose.pose.orientation.y = waypoint_data['orientation']['y']
            pose.pose.orientation.z = waypoint_data['orientation']['z']
            pose.pose.orientation.w = waypoint_data['orientation']['w']
            
            return pose
            
        except Exception as e:
            self.get_logger().error(f'Error creating pose from waypoint {name}: {e}')
            return None
    
    def start_callback(self, msg):
        """Handle incoming start navigation message"""
        command = msg.data.strip().lower()
        self.get_logger().info(f'Received command: {command}')
        
        if command == "start" and not self.is_navigating:
            if len(self.waypoints_list) > 0:
                self.start_continuous_navigation()
            else:
                self.get_logger().error('No waypoints loaded. Cannot start navigation.')
                self.speak_text("No waypoints loaded. Cannot start navigation.")
    
    def stop_callback(self, msg):
        """Handle stop command"""
        self.get_logger().info("Received stop command")
        self.stop_navigation()
    
    def stop_navigation(self):
        """Cancel current navigation and stop robot"""
        # First cancel the navigation goal if active
        if self.is_navigating and self._goal_handle is not None:
            self.get_logger().info("Canceling navigation goal")
            cancel_future = self._goal_handle.cancel_goal_async()
            cancel_future.add_done_callback(self.cancel_done_callback)
        
        # Then stop the robot's movement by sending zero velocity
        self.send_stop_velocity()
        
        # Reset navigation state
        self.is_navigating = False
        self.get_logger().info("Navigation stopped")
        self.speak_text("Navigation stopped")
    
    def cancel_done_callback(self, future):
        """Callback for goal cancellation result"""
        cancel_response = future.result()
        if len(cancel_response.goals_canceling) > 0:
            self.get_logger().info("Goal successfully canceled")
        else:
            self.get_logger().warning("Goal failed to cancel")
    
    def send_stop_velocity(self):
        """Send zero velocity command to stop the robot"""
        stop_cmd = Twist()
        stop_cmd.linear.x = 0.0
        stop_cmd.linear.y = 0.0
        stop_cmd.linear.z = 0.0
        stop_cmd.angular.x = 0.0
        stop_cmd.angular.y = 0.0
        stop_cmd.angular.z = 0.0
        
        # Publish stop command multiple times to ensure it's received
        for i in range(5):
            self.cmd_vel_publisher.publish(stop_cmd)
            self.get_logger().info(f"Published stop velocity command (attempt {i+1})")

    def start_continuous_navigation(self):
        """Start continuous navigation through all waypoints"""
        # Wait for the action server to be available
        self.get_logger().info('Waiting for action server...')
        self._action_client.wait_for_server()
        
        # Set navigating flag
        self.is_navigating = True
        
        # Create goal message for continuous navigation through all poses
        goal_msg = NavigateThroughPoses.Goal()
        goal_msg.poses = self.waypoints_list
        
        # Send the goal
        self.get_logger().info(f'Starting continuous navigation through {len(self.waypoints_list)} waypoints')
        self.speak_text("Starting continuous navigation")
        
        self._send_goal_future = self._action_client.send_goal_async(
            goal_msg, 
            feedback_callback=self.feedback_callback
        )
        self._send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()
        if not goal_handle.accepted:
            self.get_logger().error('Goal rejected')
            self.speak_text("Navigation rejected")
            self.is_navigating = False
            return

        # Store the goal handle for cancellation if needed
        self._goal_handle = goal_handle
        
        self.get_logger().info('Goal accepted')
        self._get_result_future = goal_handle.get_result_async()
        self._get_result_future.add_done_callback(self.get_result_callback)

    def get_result_callback(self, future):
        result = future.result().result
        status = future.result().status
        
        if status == GoalStatus.STATUS_SUCCEEDED:
            self.get_logger().info(f'Reached final destination: {self.final_destination}')
            
            # Get custom arrival text for final destination
            arrival_text = self.waypoints_dict[self.final_destination]['text']
            self.speak_text(f"Completed navigation. {arrival_text}")
        elif status == GoalStatus.STATUS_CANCELED:
            self.get_logger().info('Navigation was canceled')
            # Already handled in the stop_navigation method
        else:
            self.get_logger().error(f'Navigation failed with status: {status}')
            self.speak_text("Navigation failed")
            
        # Reset navigation flag - ready for next command
        self.is_navigating = False
        self._goal_handle = None
        self.get_logger().info('Ready for next navigation command')

    def feedback_callback(self, feedback_msg):
        feedback = feedback_msg.feedback
        current_waypoint = feedback.current_waypoint
        
        # Just log progress, no need to stop at intermediate points
        self.get_logger().info(f'Navigating: waypoint {current_waypoint}/{len(self.waypoints_list)}')

def main():
    rclpy.init()
    node = ContinuousWaypointFollower()
    
    # Spin until shutdown
    rclpy.spin(node)
    
    # Clean up
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()