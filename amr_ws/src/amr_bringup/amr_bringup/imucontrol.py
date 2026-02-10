#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32, Float32
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped
import serial
import threading
import time
import math
from builtin_interfaces.msg import Time
from rcl_interfaces.msg import SetParametersResult

class RobotControllerNode(Node):
    def __init__(self):
        super().__init__('robot_controller_node')
        
        # Declare parameters
        self.declare_parameter('serial_port', '/dev/arduino')
        self.declare_parameter('baud_rate', 115200)
        self.declare_parameter('cmd_vel_topic', '/cmd_vel')
        self.declare_parameter('wheel_separation', 0.38)
        self.declare_parameter('wheel_radius', 0.05)
        self.declare_parameter('ticks_per_revolution', 192)
        
        # Speed control parameters
        self.declare_parameter('max_linear_velocity', 0.8)  # m/s
        self.declare_parameter('max_angular_velocity', 0.8)  # rad/s
        self.declare_parameter('speed_scale', 1.0)          # Overall speed scaling factor (0.0-1.0)
        
        # Get parameters
        self.serial_port = self.get_parameter('serial_port').value
        self.baud_rate = self.get_parameter('baud_rate').value
        self.cmd_vel_topic = self.get_parameter('cmd_vel_topic').value
        self.wheel_separation = self.get_parameter('wheel_separation').value
        self.wheel_radius = self.get_parameter('wheel_radius').value
        self.ticks_per_revolution = self.get_parameter('ticks_per_revolution').value
        
        # Get speed control parameters
        self.max_linear_velocity = self.get_parameter('max_linear_velocity').value
        self.max_angular_velocity = self.get_parameter('max_angular_velocity').value
        self.speed_scale = self.get_parameter('speed_scale').value
        
        # Add a parameter callback to handle parameter changes
        self.add_on_set_parameters_callback(self.parameters_callback)
        
        # Create publishers for encoder data
        self.left_encoder_publisher = self.create_publisher(
            Int32, 
            'left_encoder_ticks', 
            10)
        self.right_encoder_publisher = self.create_publisher(
            Int32, 
            'right_encoder_ticks', 
            10)
        
        # Create publisher for odometry
        self.odom_pub = self.create_publisher(Odometry, 'odom', 10)
        
        # Create publisher for current speed
        self.speed_pub = self.create_publisher(Float32, 'current_speed', 10)
        
        # TF2 broadcaster
        self.tf_broadcaster = TransformBroadcaster(self)
        
        # Subscribe to cmd_vel messages
        self.cmd_vel_subscription = self.create_subscription(
            Twist,
            self.cmd_vel_topic,
            self.cmd_vel_callback,
            10)
        
        # Initialize serial connection
        try:
            self.serial_conn = serial.Serial(
                port=self.serial_port,
                baudrate=self.baud_rate,
                timeout=1.0
            )
            time.sleep(2)  # Wait for Arduino to reset
            self.get_logger().info(f'Connected to Arduino on {self.serial_port}')
        except serial.SerialException as e:
            self.get_logger().error(f'Failed to connect to serial port: {e}')
            raise e
        
        # Robot state
        self.x = 0.0
        self.y = 0.0
        self.theta = 0.0
        self.left_encoder_prev = 0
        self.right_encoder_prev = 0
        self.last_time = self.get_clock().now()
        self.current_linear_speed = 0.0
        
        # Pre-allocate these objects to avoid repeated creation
        self.left_msg = Int32()
        self.right_msg = Int32()
        self.speed_msg = Float32()
        
        # Start the serial reading thread
        self.stop_thread = False
        self.serial_thread = threading.Thread(target=self.read_serial)
        self.serial_thread.daemon = True
        self.serial_thread.start()
        
        # Create a timer to publish current speed
        self.timer = self.create_timer(1.0, self.publish_current_speed)
        
        self.get_logger().info('Robot controller node initialized')
        self.get_logger().info(f'Listening for cmd_vel input on {self.cmd_vel_topic}')
        self.get_logger().info(f'Max linear velocity: {self.max_linear_velocity} m/s')
        self.get_logger().info(f'Max angular velocity: {self.max_angular_velocity} rad/s')
        self.get_logger().info(f'Speed scale: {self.speed_scale}')
    
    def parameters_callback(self, params):
        """Handle parameter updates"""
        result = SetParametersResult()
        result.successful = True
        
        for param in params:
            if param.name == 'max_linear_velocity':
                if param.value > 0.0:
                    self.max_linear_velocity = param.value
                    self.get_logger().info(f'Updated max linear velocity: {self.max_linear_velocity} m/s')
                else:
                    self.get_logger().warn('Max linear velocity must be positive')
                    result.successful = False
                    
            elif param.name == 'max_angular_velocity':
                if param.value > 0.0:
                    self.max_angular_velocity = param.value
                    self.get_logger().info(f'Updated max angular velocity: {self.max_angular_velocity} rad/s')
                else:
                    self.get_logger().warn('Max angular velocity must be positive')
                    result.successful = False
                    
            elif param.name == 'speed_scale':
                if 0.0 <= param.value <= 1.0:
                    self.speed_scale = param.value
                    self.get_logger().info(f'Updated speed scale: {self.speed_scale}')
                else:
                    self.get_logger().warn('Speed scale must be between 0.0 and 1.0')
                    result.successful = False
        
        return result
    
    def publish_current_speed(self):
        """Publish the current linear speed"""
        self.speed_msg.data = self.current_linear_speed
        self.speed_pub.publish(self.speed_msg)
    
    def cmd_vel_callback(self, msg):
        """
        Handle incoming velocity commands from cmd_vel
        and forward to Arduino in the expected format
        """
        try:
            # Extract linear and angular velocities
            linear_vel = msg.linear.x  # m/s
            angular_vel = msg.angular.z  # rad/s
            
            # Apply speed scaling factor
            linear_vel *= self.speed_scale
            angular_vel *= self.speed_scale
            
            # Limit linear velocity to maximum
            if abs(linear_vel) > self.max_linear_velocity:
                linear_vel = self.max_linear_velocity if linear_vel > 0 else -self.max_linear_velocity
                
            # Limit angular velocity to maximum
            if abs(angular_vel) > self.max_angular_velocity:
                angular_vel = self.max_angular_velocity if angular_vel > 0 else -self.max_angular_velocity
            
            # Calculate left and right motor speeds (differential drive)
            left_speed = linear_vel - (angular_vel * self.wheel_separation) * 1.5
            right_speed = linear_vel + (angular_vel * self.wheel_separation) * 1.5
            
            # Normalize if values exceed [-1, 1]
            max_value = max(abs(left_speed), abs(right_speed))
            if max_value > 1.0:
                left_speed /= max_value
                right_speed /= max_value
            
            # Format command for Arduino: <L:leftSpeed,R:rightSpeed>
            command = f"<L:{left_speed:.2f},R:{right_speed:.2f}>"
            
            # Only log commands at debug level, not info
            self.get_logger().debug(f'Sent to Arduino: {command}')
            
            # Send the command to Arduino
            self.serial_conn.write(command.encode())
            
        except Exception as e:
            self.get_logger().error(f'Error processing cmd_vel: {e}')
    
    def read_serial(self):
        """Thread function to read serial data continuously"""
        while not self.stop_thread:
            try:
                if self.serial_conn.in_waiting > 0:
                    line = self.serial_conn.readline().decode('utf-8').strip()
                    
                    # Process encoder data format: encoder_data:left,right
                    if line.startswith('encoder_data:'):
                        data_part = line.split('encoder_data:')[1]
                        left_ticks, right_ticks = map(int, data_part.split(','))
                        
                        # Update and publish messages using pre-allocated objects
                        self.left_msg.data = left_ticks
                        self.right_msg.data = right_ticks
                        
                        self.left_encoder_publisher.publish(self.left_msg)
                        self.right_encoder_publisher.publish(self.right_msg)
                        
                        # Also publish odometry based on encoder data
                        self.publish_odometry(left_ticks, right_ticks)
                        
                    # Process alternative encoder data format: e:left,right
                    elif line.startswith('e:'):
                        encoder_data = line[2:].split(',')
                        if len(encoder_data) == 2:
                            left_ticks = int(encoder_data[0])
                            right_ticks = int(encoder_data[1])
                            
                            # Update and publish messages using pre-allocated objects
                            self.left_msg.data = left_ticks
                            self.right_msg.data = right_ticks
                            
                            self.left_encoder_publisher.publish(self.left_msg)
                            self.right_encoder_publisher.publish(self.right_msg)
                            
                            # Also publish odometry based on encoder data
                            self.publish_odometry(left_ticks, right_ticks)
                    
                    # Process IMU data if provided
                    elif line.startswith('imu_data:'):
                        # For future implementation - could publish IMU data as sensor_msgs/Imu
                        pass
                    else:
                        # Print other messages from Arduino for debugging (only if non-empty)
                        if line:
                            self.get_logger().debug(f'Arduino: {line}')
                else:
                    # Sleep when no data is available to prevent CPU hogging
                    time.sleep(0.001)  # 1ms sleep to prevent tight loop
                    
            except Exception as e:
                self.get_logger().error(f'Error reading serial data: {e}')
                time.sleep(1.0)  # Wait a bit before trying again
    
    def publish_odometry(self, left_encoder, right_encoder):
        """
        Calculate and publish odometry based on encoder counts
        """
        # FIX: Negate left encoder (motor/encoder wired in reverse)
        left_encoder = -left_encoder

        # Calculate encoder deltas
        left_delta = left_encoder - self.left_encoder_prev
        right_delta = right_encoder - self.right_encoder_prev
        
        # Update previous encoder values
        self.left_encoder_prev = left_encoder
        self.right_encoder_prev = right_encoder
        
        # Calculate wheel travel distances (meters)
        left_dist = 2.0 * math.pi * self.wheel_radius * left_delta / self.ticks_per_revolution
        right_dist = 2.0 * math.pi * self.wheel_radius * right_delta / self.ticks_per_revolution
        
        # Calculate robot center travel distance and rotation
        dist = (left_dist + right_dist) / 2.0
        delta_theta = (right_dist - left_dist) / self.wheel_separation
        
        # Current time - use proper ROS2 time difference calculation
        current_time = self.get_clock().now()
        dt = (current_time - self.last_time).nanoseconds / 1e9
        self.last_time = current_time
        
        # Don't update if time difference is too small
        if dt < 0.001:
            return
            
        # Calculate velocities
        linear_vel = dist / dt if dt > 0 else 0.0
        angular_vel = delta_theta / dt if dt > 0 else 0.0
        
        # Update current speed for publishing
        self.current_linear_speed = linear_vel
        
        # Update robot position
        self.x += dist * math.cos(self.theta + delta_theta/2)
        self.y += dist * math.sin(self.theta + delta_theta/2)
        self.theta += delta_theta
        
        # Create and publish transform
        t = TransformStamped()
        t.header.stamp = current_time.to_msg()
        t.header.frame_id = 'odom'
        t.child_frame_id = 'base_footprint'
        t.transform.translation.x = self.x
        t.transform.translation.y = self.y
        t.transform.translation.z = 0.0
        
        # For 2D robot, just need yaw rotation
        q = self.euler_to_quaternion(0, 0, self.theta)
        t.transform.rotation.x = q[0]
        t.transform.rotation.y = q[1]
        t.transform.rotation.z = q[2]
        t.transform.rotation.w = q[3]
        
        # Send the transform
        self.tf_broadcaster.sendTransform(t)
        
        # Create and publish odometry message
        odom = Odometry()
        odom.header.stamp = current_time.to_msg()
        odom.header.frame_id = "odom"
        odom.child_frame_id = "base_footprint"
        
        # Position
        odom.pose.pose.position.x = self.x
        odom.pose.pose.position.y = self.y
        odom.pose.pose.position.z = 0.0
        
        # Orientation (quaternion)
        odom.pose.pose.orientation.x = q[0]
        odom.pose.pose.orientation.y = q[1]
        odom.pose.pose.orientation.z = q[2]
        odom.pose.pose.orientation.w = q[3]
        
        # Velocity
        odom.twist.twist.linear.x = linear_vel
        odom.twist.twist.angular.z = angular_vel
        
        # Publish odometry
        self.odom_pub.publish(odom)
    
    def euler_to_quaternion(self, roll, pitch, yaw):
        """
        Convert Euler angles to quaternion
        """
        cy = math.cos(yaw * 0.5)
        sy = math.sin(yaw * 0.5)
        cp = math.cos(pitch * 0.5)
        sp = math.sin(pitch * 0.5)
        cr = math.cos(roll * 0.5)
        sr = math.sin(roll * 0.5)

        q = [0] * 4
        q[0] = sr * cp * cy - cr * sp * sy
        q[1] = cr * sp * cy + sr * cp * sy
        q[2] = cr * cp * sy - sr * sp * cy
        q[3] = cr * cp * cy + sr * sp * sy

        return q
    
    def destroy_node(self):
        """Clean up on node shutdown"""
        self.get_logger().info('Shutting down robot controller node')
        self.stop_thread = True
        if self.serial_thread.is_alive():
            self.serial_thread.join(timeout=1.0)
        
        # Send stop command before closing
        try:
            # Send using the Arduino-compatible format
            stop_cmd = "<L:0.00,R:0.00>"
            self.serial_conn.write(stop_cmd.encode())
        except Exception:
            pass
        
        if hasattr(self, 'serial_conn') and self.serial_conn.is_open:
            self.serial_conn.close()
            self.get_logger().info('Serial connection closed')
        
        super().destroy_node()

def main(args=None):
    rclpy.init(args=args)
    
    robot_controller_node = RobotControllerNode()
    
    try:
        rclpy.spin(robot_controller_node)
    except KeyboardInterrupt:
        pass
    finally:
        robot_controller_node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()