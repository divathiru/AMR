#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped, Twist
from nav_msgs.msg import Path
from sensor_msgs.msg import Joy, LaserScan
from tf2_ros import TransformException
from tf2_ros.buffer import Buffer
from tf2_ros.transform_listener import TransformListener
import yaml
import os
import math
import numpy as np
import subprocess
from gtts import gTTS
import pygame
from ament_index_python.packages import get_package_share_directory

class StraightPathFollower(Node):
    def __init__(self):
        super().__init__('straight_path_follower')
        
        # Parameters
        self.declare_parameter('waypoints_file', 'waypoints.yaml')
        self.declare_parameter('linear_speed', 0.15)  # Reduced speed (m/s)
        self.declare_parameter('goal_tolerance', 0.1)  # meters
        self.declare_parameter('control_frequency', 20.0)  # Hz
        self.declare_parameter('max_angular_speed', 0.3)  # rad/s
        self.declare_parameter('joystick_y_button', 3)  # Y button index (default is 3)
        self.declare_parameter('obstacle_distance', 0.5)  # Obstacle detection distance in meters (50cm)
        self.declare_parameter('obstacle_angle_range', 30.0)  # Angle range to check for obstacles (degrees)
        self.declare_parameter('scan_topic', 'scan')  # LaserScan topic name
        self.declare_parameter('turn_x_position', 7.0)  # X position where the turn should happen
        self.declare_parameter('turn_angle', 15.0)  # Slight right turn angle in degrees
        self.declare_parameter('destination_name', 'Mobile Robotics Laboratory')  # Name of the destination
        
        self.waypoints_file = self.get_parameter('waypoints_file').get_parameter_value().string_value
        self.linear_speed = self.get_parameter('linear_speed').get_parameter_value().double_value
        self.goal_tolerance = self.get_parameter('goal_tolerance').get_parameter_value().double_value
        self.control_frequency = self.get_parameter('control_frequency').get_parameter_value().double_value
        self.max_angular_speed = self.get_parameter('max_angular_speed').get_parameter_value().double_value
        self.joystick_y_button = self.get_parameter('joystick_y_button').get_parameter_value().integer_value
        self.obstacle_distance = self.get_parameter('obstacle_distance').get_parameter_value().double_value
        self.obstacle_angle_range = self.get_parameter('obstacle_angle_range').get_parameter_value().double_value
        self.scan_topic = self.get_parameter('scan_topic').get_parameter_value().string_value
        self.turn_x_position = self.get_parameter('turn_x_position').get_parameter_value().double_value
        self.turn_angle = self.get_parameter('turn_angle').get_parameter_value().double_value
        self.destination_name = self.get_parameter('destination_name').get_parameter_value().string_value
        
        # Publishers
        self.cmd_vel_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        self.path_pub = self.create_publisher(Path, 'straight_path', 10)
        
        # Subscriptions
        self.joy_subscription = self.create_subscription(
            Joy,
            'joy',
            self.joy_callback,
            10)
            
        self.scan_subscription = self.create_subscription(
            LaserScan,
            self.scan_topic,
            self.scan_callback,
            10)
        
        # TF listener
        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)
        
        # Load waypoints and extract the final x goal
        self.waypoints = self.load_waypoints()
        if not self.waypoints:
            self.get_logger().error('No waypoints loaded, exiting')
            return
        
        # Get the final x goal from the last waypoint
        self.final_x_goal = self.waypoints[-1]['position']['x']
        self.goal_reached = False
        self.emergency_stop = False
        self.obstacle_detected = False
        self.latest_scan = None
        
        # Turn-related variables
        self.turn_executed = False
        self.turn_offset_y = 0.0  # Will be calculated when we make the turn
        
        # Generate a path with a turn at x=7
        self.path_with_turn = self.generate_path_with_turn()
        
        # Publish the path for visualization
        self.publish_path()
        
        # Create a timer for the control loop
        self.timer = self.create_timer(1.0/self.control_frequency, self.control_loop)
        
        # Initialize voice system
        pygame.mixer.init()
        
        # Announce that the robot is ready
        self.speak_text(f"Robot initialized. Destination: {self.destination_name}")
        
        self.get_logger().info(f'Path follower initialized with final x goal: {self.final_x_goal}')
        self.get_logger().info(f'Will make a slight right turn at x={self.turn_x_position}')
        self.get_logger().info(f'Press Y button (index {self.joystick_y_button}) on joystick for emergency stop')
        self.get_logger().info(f'Obstacle detection active at {self.obstacle_distance} meters in front')

    def joy_callback(self, msg):
        """Process joystick messages and check for emergency stop button."""
        # Check if the Y button is pressed
        if len(msg.buttons) > self.joystick_y_button and msg.buttons[self.joystick_y_button] == 1:
            if not self.emergency_stop:
                self.emergency_stop = True
                self.get_logger().info("EMERGENCY STOP ACTIVATED - Y button pressed!")
                self.stop_robot()
                # Announce emergency stop
                self.speak_text("Emergency stop activated!")

    def scan_callback(self, msg):
        """Process LaserScan messages and check for obstacles."""
        self.latest_scan = msg
        # Check for obstacles is done in the control loop to coordinate with movement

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
            
            # Initialize pygame if not already initialized
            if not pygame.mixer.get_init():
                pygame.mixer.init()
            
            # Play audio at maximum volume
            pygame.mixer.music.load(audio_file)
            pygame.mixer.music.set_volume(1.0)  # Full volume
            pygame.mixer.music.play()
            
            # Wait for audio to finish
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
                
            # Cleanup audio file
            os.remove(audio_file)
            
            self.get_logger().info(f'Announced: {message}')
            return True
        except Exception as e:
            self.get_logger().error(f'Failed to make announcement: {e}')
            return False
            
    def check_for_obstacles(self):
        """Check for obstacles in front of the robot within specified distance."""
        if self.latest_scan is None:
            return False
            
        # Convert obstacle_angle_range from degrees to radians
        angle_range_rad = math.radians(self.obstacle_angle_range)
        
        # Calculate the angle indices corresponding to the front of the robot
        # The LaserScan message has angle_min, angle_max, and angle_increment
        angle_min = self.latest_scan.angle_min
        angle_max = self.latest_scan.angle_max
        angle_increment = self.latest_scan.angle_increment
        
        # Calculate indices for the front sector of the scan
        front_angle_min = -angle_range_rad / 2
        front_angle_max = angle_range_rad / 2
        
        # Convert angles to indices
        min_index = int((front_angle_min - angle_min) / angle_increment)
        max_index = int((front_angle_max - angle_min) / angle_increment)
        
        # Ensure indices are within range
        min_index = max(0, min_index)
        max_index = min(len(self.latest_scan.ranges) - 1, max_index)
        
        # Check if any reading in the front sector is less than obstacle_distance
        for i in range(min_index, max_index + 1):
            range_value = self.latest_scan.ranges[i]
            # Skip invalid readings (too close, too far, or inf)
            if range_value < self.latest_scan.range_min or range_value > self.latest_scan.range_max:
                continue
                
            if range_value < self.obstacle_distance:
                # Log the obstacle detection with the specific range
                self.get_logger().info(f"Obstacle detected at {range_value:.2f} meters, waiting...")
                # Announce obstacle if this is the first detection
                if not self.obstacle_detected:
                    self.speak_text(f"Obstacle detected {range_value:.1f} meters ahead. Waiting.")
                return True
                
        return False

    def stop_robot(self):
        """Immediately stop the robot."""
        cmd_vel = Twist()
        # Set all velocities to zero
        cmd_vel.linear.x = 0.0
        cmd_vel.linear.y = 0.0
        cmd_vel.linear.z = 0.0
        cmd_vel.angular.x = 0.0
        cmd_vel.angular.y = 0.0
        cmd_vel.angular.z = 0.0
        
        # Publish zero velocity command multiple times to ensure it's received
        for _ in range(5):
            self.cmd_vel_pub.publish(cmd_vel)
            rclpy.sleep(0.01)
        
        self.get_logger().info("Robot stopped")

    def load_waypoints(self):
        """Load waypoints from YAML file."""
        try:
            # Try to find the file in the package share directory
            package_share_dir = get_package_share_directory('amr_bringup')
            file_path = os.path.join(package_share_dir, 'config', self.waypoints_file)
            
            # If not found, look for it in the current directory
            if not os.path.exists(file_path):
                file_path = self.waypoints_file
                
            self.get_logger().info(f'Loading waypoints from: {file_path}')
            
            with open(file_path, 'r') as file:
                data = yaml.safe_load(file)
            
            waypoints = []
            for point in data['waypoints']:
                waypoint = {
                    'name': point['name'],
                    'position': {
                        'x': point['position']['x'],
                        'y': point['position']['y'],
                        'z': point['position']['z']
                    },
                    'orientation': {
                        'x': point['orientation']['x'],
                        'y': point['orientation']['y'],
                        'z': point['orientation']['z'],
                        'w': point['orientation']['w']
                    }
                }
                waypoints.append(waypoint)
                
            return waypoints
            
        except Exception as e:
            self.get_logger().error(f'Failed to load waypoints: {e}')
            return []

    def generate_path_with_turn(self):
        """Generate a path with a slight right turn at x=7."""
        path = []
        
        # Get starting position
        start_x = 0.0
        # Try to get the robot's current position if available
        robot_pose = self.get_robot_pose()
        if robot_pose:
            start_x = robot_pose['position']['x']
            start_y = robot_pose['position']['y']
        else:
            # If we can't get the robot pose, use a default y value
            start_y = 0.0
        
        # Calculate the total distance
        distance_to_turn = self.turn_x_position - start_x
        distance_after_turn = self.final_x_goal - self.turn_x_position
        
        # Make sure we have positive distances (robot moving forward)
        if distance_to_turn < 0:
            self.get_logger().warn(f"Robot already past turn point at x={self.turn_x_position}")
        
        # Convert turn angle from degrees to radians
        turn_angle_rad = math.radians(self.turn_angle)
        
        # Calculate the y offset that will be created by the turn
        # For a right turn, the y offset will be negative (moving down in y)
        # tan(angle) = opposite/adjacent, so y_offset = distance_after_turn * tan(angle)
        y_offset = distance_after_turn * math.tan(turn_angle_rad)
        
        # Part 1: Path to the turn point (straight line)
        steps_to_turn = max(10, int(abs(distance_to_turn) / 0.1))
        for i in range(steps_to_turn + 1):
            t = i / steps_to_turn
            x = start_x + t * distance_to_turn
            # Keep y value constant for a straight path
            y = start_y
            
            point = {
                'position': {
                    'x': x,
                    'y': y,
                    'z': 0.0
                },
                'orientation': {
                    'x': 0.0,
                    'y': 0.0,
                    'z': 0.0,
                    'w': 1.0  # Straight forward orientation
                }
            }
            path.append(point)
        
        # Part 2: Path after the turn
        steps_after_turn = max(10, int(abs(distance_after_turn) / 0.1))
        
        # Calculate the orientation quaternion for the slight right turn
        # For a simple right turn, we can just estimate the quaternion components
        # For small angles, we can use the approximation: 
        # q.w = cos(angle/2), q.z = -sin(angle/2) for a turn around the z-axis
        q_w = math.cos(turn_angle_rad / 2)
        q_z = -math.sin(turn_angle_rad / 2)  # Negative for right turn
        
        for i in range(steps_after_turn + 1):
            t = i / steps_after_turn
            x = self.turn_x_position + t * distance_after_turn
            # Gradually increase the y offset for the turn
            y = start_y - t * y_offset  # Subtract for a right turn
            
            point = {
                'position': {
                    'x': x,
                    'y': y,
                    'z': 0.0
                },
                'orientation': {
                    'x': 0.0,
                    'y': 0.0,
                    'z': q_z,
                    'w': q_w
                }
            }
            path.append(point)
        
        self.get_logger().info(f"Generated path with {len(path)} points including a {self.turn_angle} degree right turn at x={self.turn_x_position}")
        return path

    def publish_path(self):
        """Publish the path with turn for visualization."""
        path_msg = Path()
        path_msg.header.stamp = self.get_clock().now().to_msg()
        path_msg.header.frame_id = 'map'
        
        for point in self.path_with_turn:
            pose = PoseStamped()
            pose.header.frame_id = 'map'
            pose.header.stamp = self.get_clock().now().to_msg()
            
            pose.pose.position.x = point['position']['x']
            pose.pose.position.y = point['position']['y']
            pose.pose.position.z = point['position'].get('z', 0.0)
            
            pose.pose.orientation.x = point['orientation']['x']
            pose.pose.orientation.y = point['orientation']['y']
            pose.pose.orientation.z = point['orientation']['z']
            pose.pose.orientation.w = point['orientation']['w']
                
            path_msg.poses.append(pose)
        
        self.path_pub.publish(path_msg)
        self.get_logger().info("Published path with turn for visualization")

    def get_robot_pose(self):
        """Get the current robot pose in the map frame."""
        try:
            trans = self.tf_buffer.lookup_transform(
                'map',
                'base_link',
                rclpy.time.Time())
                
            robot_pose = {
                'position': {
                    'x': trans.transform.translation.x,
                    'y': trans.transform.translation.y,
                    'z': trans.transform.translation.z
                },
                'orientation': {
                    'x': trans.transform.rotation.x,
                    'y': trans.transform.rotation.y,
                    'z': trans.transform.rotation.z,
                    'w': trans.transform.rotation.w
                }
            }
            return robot_pose
            
        except TransformException as ex:
            self.get_logger().warning(f'Could not get robot pose: {ex}')
            return None
    
    def quaternion_to_yaw(self, quat):
        """Convert quaternion to yaw angle."""
        # Use the atan2 of 2*xy-2*zw, 1-2*y^2-2*z^2 for yaw extraction
        siny_cosp = 2.0 * (quat['w'] * quat['z'] + quat['x'] * quat['y'])
        cosy_cosp = 1.0 - 2.0 * (quat['y'] * quat['y'] + quat['z'] * quat['z'])
        return math.atan2(siny_cosp, cosy_cosp)

    def control_loop(self):
        """Main control loop for following the path with a turn."""
        # Check if emergency stop or goal reached
        if self.emergency_stop or self.goal_reached:
            # If emergency stop activated or goal already reached, don't do anything
            return
            
        # Check for obstacles
        current_obstacle_state = self.check_for_obstacles()
        
        # State transition: no obstacle -> obstacle
        if not self.obstacle_detected and current_obstacle_state:
            self.obstacle_detected = True
            self.get_logger().info("Obstacle detected! Stopping until path is clear.")
            self.stop_robot()
            return
            
        # State transition: obstacle -> no obstacle
        if self.obstacle_detected and not current_obstacle_state:
            self.obstacle_detected = False
            self.get_logger().info("Path is clear, resuming movement.")
            # Announce resuming movement
            self.speak_text("Path is clear. Resuming movement.")
            
        # If there's still an obstacle, don't move
        if self.obstacle_detected:
            self.stop_robot()
            return
            
        # Get current robot pose
        robot_pose = self.get_robot_pose()
        if not robot_pose:
            return
            
        # Calculate distance to final goal
        current_x = robot_pose['position']['x']
        current_y = robot_pose['position']['y']
        x_distance = self.final_x_goal - current_x
        
        # Check if we're close enough to the final goal
        if abs(x_distance) < self.goal_tolerance:
            # We've reached the goal, stop the robot
            cmd_vel = Twist()
            self.cmd_vel_pub.publish(cmd_vel)
            self.goal_reached = True
            self.get_logger().info(f"Goal reached! Final position: x={current_x}, y={current_y}")
            # Announce arrival at destination
            self.speak_text(f"Reached {self.destination_name}")
            return
        
        # Determine which phase we're in (before or after the turn)
        before_turn = current_x < self.turn_x_position
        near_turn = abs(current_x - self.turn_x_position) < 0.5  # Within 0.5m of turn point
        
        # Get robot's current orientation
        robot_yaw = self.quaternion_to_yaw(robot_pose['orientation'])
        
        # Calculate desired yaw based on current phase
        if before_turn:
            # Before the turn, head straight east (yaw = 0)
            desired_yaw = 0.0 if x_distance > 0 else math.pi
        else:
            # After passing the turn point, adjust yaw to the turn angle
            # For a right turn (positive angle in our convention), the yaw will be negative
            desired_yaw = -math.radians(self.turn_angle) if x_distance > 0 else math.pi + math.radians(self.turn_angle)
            
            # Record that we've executed the turn
            if not self.turn_executed and not near_turn:
                self.turn_executed = True
                self.get_logger().info(f"Executed turn at x={current_x}, new heading: {math.degrees(desired_yaw):.1f} degrees")
                # Announce the turn
                self.speak_text("Making a right turn")
        
        # Calculate the yaw difference (for rotation)
        yaw_diff = desired_yaw - robot_yaw
        # Normalize angle to [-pi, pi]
        while yaw_diff > math.pi:
            yaw_diff -= 2.0 * math.pi
        while yaw_diff < -math.pi:
            yaw_diff += 2.0 * math.pi
        
        # Create velocity command
        cmd_vel = Twist()
        
        # Set angular velocity proportionally to the yaw difference
        # with a maximum limit for smooth movement
        cmd_vel.angular.z = max(min(yaw_diff * 1.5, self.max_angular_speed), -self.max_angular_speed)
        
        # Only move forward if we're mostly pointing in the right direction
        if abs(yaw_diff) < 0.3:  # About 17 degrees
            # Set linear velocity (use slower speed when approaching the goal or when near the turn)
            if abs(x_distance) < 1.0 or near_turn:
                # Slow down as we approach the goal or turn
                speed_factor = min(abs(x_distance), 0.5 if near_turn else 1.0)
                cmd_vel.linear.x = min(self.linear_speed, self.linear_speed * speed_factor)
            else:
                cmd_vel.linear.x = self.linear_speed
        
        # Publish velocity command
        self.cmd_vel_pub.publish(cmd_vel)
        
        # Log when approaching or passing the turn point
        if near_turn and not self.turn_executed:
            self.get_logger().info(f"Approaching turn point at x={self.turn_x_position}")
            # Announce approaching turn point
            self.speak_text("Approaching turn point")

def main():
    rclpy.init()
    node = StraightPathFollower()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()