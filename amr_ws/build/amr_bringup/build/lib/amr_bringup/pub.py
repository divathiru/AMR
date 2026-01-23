#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped
import serial
import time
import math
from builtin_interfaces.msg import Time

class ArduinoRobotController(Node):
    def __init__(self):
        super().__init__('arduino_robot_controller')
        
        # Parameters (modify as needed)
        self.declare_parameter('port', '/dev/ttyUSB0')
        self.declare_parameter('baud_rate', 115200)
        self.declare_parameter('wheel_separation', 0.38)
        self.declare_parameter('wheel_radius', 0.05)
        self.declare_parameter('ticks_per_revolution', 192)
        
        self.port = self.get_parameter('port').value
        self.baud_rate = self.get_parameter('baud_rate').value
        self.wheel_separation = self.get_parameter('wheel_separation').value
        self.wheel_radius = self.get_parameter('wheel_radius').value
        self.ticks_per_revolution = self.get_parameter('ticks_per_revolution').value
        
        # Setup serial connection to Arduino
        try:
            self.serial_conn = serial.Serial(self.port, self.baud_rate, timeout=1)
            self.get_logger().info(f"Connected to Arduino on {self.port}")
            time.sleep(2)  # Give Arduino time to reset
        except serial.SerialException as e:
            self.get_logger().error(f"Failed to connect to Arduino: {e}")
            exit(1)
        
        # ROS2 Publishers and Subscribers
        self.cmd_vel_sub = self.create_subscription(
            Twist,
            'cmd_vel',
            self.cmd_vel_callback,
            10
        )
        self.odom_pub = self.create_publisher(Odometry, 'odom', 10)
        
        # TF2 broadcaster
        self.tf_broadcaster = TransformBroadcaster(self)
        
        # Robot state
        self.x = 0.0
        self.y = 0.0
        self.theta = 0.0
        self.left_encoder_prev = 0
        self.right_encoder_prev = 0
        self.last_time = self.get_clock().now()
        
        # Timer for reading from Arduino
        self.create_timer(0.01, self.read_from_arduino)

    def cmd_vel_callback(self, msg):
        """
        Handle incoming velocity commands from teleop_twist_keyboard
        and forward to Arduino
        """
        # Extract linear and angular velocities
        linear_vel = msg.linear.x  # m/s
        angular_vel = msg.angular.z  # rad/s
        
        # Send to Arduino
        command = f"{linear_vel},{angular_vel}\n"
        self.serial_conn.write(command.encode())
        self.get_logger().debug(f"Sent to Arduino: {command.strip()}")

    def read_from_arduino(self):
        """
        Read encoder data from Arduino and publish odometry
        """
        if self.serial_conn.in_waiting > 0:
            try:
                line = self.serial_conn.readline().decode().strip()
                
                # Process encoder data
                if line.startswith('e:'):
                    encoder_data = line[2:].split(',')
                    if len(encoder_data) == 2:
                        left_encoder = int(encoder_data[0])
                        right_encoder = int(encoder_data[1])
                        self.publish_odometry(left_encoder, right_encoder)
            except Exception as e:
                self.get_logger().error(f"Error reading from Arduino: {e}")

    def publish_odometry(self, left_encoder, right_encoder):
        """
        Calculate and publish odometry based on encoder counts
        """
        # Calculate encoder deltas
        left_delta = left_encoder - self.left_encoder_prev
        right_delta = right_encoder - self.right_encoder_prev
        
        # Update previous encoder values
        self.left_encoder_prev = left_encoder
        self.right_encoder_prev = right_encoder
        
        # Calculate wheel travel distances (meters)
        left_dist = 2 * math.pi * self.wheel_radius * left_delta / self.ticks_per_revolution
        right_dist = 2 * math.pi * self.wheel_radius * right_delta / self.ticks_per_revolution
        
        # Calculate robot center travel distance and rotation
        dist = (left_dist + right_dist) / 2.0
        delta_theta = (right_dist - left_dist) / self.wheel_separation
        
        # Current time
        current_time = self.get_clock().now()
        dt = (current_time.nanoseconds - self.last_time.nanoseconds) / 1e9
        self.last_time = current_time
        
        # Don't update if time difference is too small
        if dt < 0.001:
            return
            
        # Calculate velocities
        linear_vel = dist / dt
        angular_vel = delta_theta / dt
        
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

    def shutdown(self):
        """
        Clean shutdown
        """
        # Stop the robot
        stop_cmd = "0.0,0.0\n"
        self.serial_conn.write(stop_cmd.encode())
        self.get_logger().info("Shutting down Arduino robot controller")
        self.serial_conn.close()

def main(args=None):
    rclpy.init(args=args)
    node = ArduinoRobotController()
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.shutdown()
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()