#!/usr/bin/env python3

import os
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseWithCovarianceStamped
import yaml
from ament_index_python.packages import get_package_share_directory
import time

class WaypointInitializer(Node):
    def __init__(self):
        super().__init__('waypoint_initializer')
        
        # Declare parameters
        self.declare_parameter('waypoints_folder', '')  # Path to waypoints folder
        self.declare_parameter('waypoints_file', 'waypoints.yaml')  # Default waypoints filename
        
        # Get parameters
        waypoints_folder = self.get_parameter('waypoints_folder').value
        waypoints_file = self.get_parameter('waypoints_file').value
        
        # If waypoints_folder is empty, try to find it in common locations
        if not waypoints_folder:
            try:
                # Try to find in robot_navigation package (or replace with your package name)
                waypoints_folder = os.path.join(
                    get_package_share_directory('robot_navigation'), 
                    'config', 
                    'waypoints'
                )
                self.get_logger().info(f'Using default waypoints folder: {waypoints_folder}')
            except Exception as e:
                self.get_logger().error(f'Could not find default waypoints folder: {str(e)}')
                self.get_logger().error('Please specify waypoints_folder parameter')
                return
        
        # Full path to waypoints file
        waypoints_path = os.path.join(waypoints_folder, waypoints_file)
        
        if not os.path.exists(waypoints_path):
            self.get_logger().error(f'Waypoints file not found: {waypoints_path}')
            return
        
        # Create publisher for initial pose
        self.initial_pose_pub = self.create_publisher(
            PoseWithCovarianceStamped, 
            'initialpose', 
            10
        )
        
        # Short delay to ensure publisher is ready
        time.sleep(1.0)
        
        # Load waypoints and set initial pose
        self.load_waypoints_and_set_home(waypoints_path)
    
    def load_waypoints_and_set_home(self, waypoints_path):
        self.get_logger().info(f'Loading waypoints from: {waypoints_path}')
        
        try:
            with open(waypoints_path, 'r') as file:
                waypoints_data = yaml.safe_load(file)
                
            # Look for the home waypoint
            home_waypoint = None
            
            # Handle different possible YAML structures
            if isinstance(waypoints_data, dict):
                if 'waypoints' in waypoints_data and isinstance(waypoints_data['waypoints'], list):
                    # Format: {waypoints: [{name: home, position: {...}}, ...]}
                    for waypoint in waypoints_data['waypoints']:
                        if waypoint.get('name') == 'home':
                            home_waypoint = waypoint
                            break
                elif 'home' in waypoints_data:
                    # Format: {home: {position: {...}, orientation: {...}}}
                    home_waypoint = {'name': 'home', **waypoints_data['home']}
            elif isinstance(waypoints_data, list):
                # Format: [{name: home, position: {...}}, ...]
                for waypoint in waypoints_data:
                    if waypoint.get('name') == 'home':
                        home_waypoint = waypoint
                        break
            
            if not home_waypoint:
                self.get_logger().error('No home waypoint found in the waypoints file')
                return
            
            self.get_logger().info(f'Found home waypoint: {home_waypoint}')
            self.publish_initial_pose(home_waypoint)
            
        except Exception as e:
            self.get_logger().error(f'Error loading waypoints file: {str(e)}')
    
    def publish_initial_pose(self, waypoint):
        """Publish the waypoint as the initial pose for the robot."""
        msg = PoseWithCovarianceStamped()
        msg.header.frame_id = 'map'
        msg.header.stamp = self.get_clock().now().to_msg()
        
        # Extract position
        if 'position' in waypoint:
            pos = waypoint['position']
            msg.pose.pose.position.x = pos.get('x', 0.0)
            msg.pose.pose.position.y = pos.get('y', 0.0)
            msg.pose.pose.position.z = pos.get('z', 0.0)
        elif 'pose' in waypoint and 'position' in waypoint['pose']:
            pos = waypoint['pose']['position']
            msg.pose.pose.position.x = pos.get('x', 0.0)
            msg.pose.pose.position.y = pos.get('y', 0.0)
            msg.pose.pose.position.z = pos.get('z', 0.0)
        else:
            self.get_logger().error('No position information found in home waypoint')
            return
        
        # Extract orientation
        if 'orientation' in waypoint:
            orient = waypoint['orientation']
            msg.pose.pose.orientation.x = orient.get('x', 0.0)
            msg.pose.pose.orientation.y = orient.get('y', 0.0)
            msg.pose.pose.orientation.z = orient.get('z', 0.0)
            msg.pose.pose.orientation.w = orient.get('w', 1.0)
        elif 'pose' in waypoint and 'orientation' in waypoint['pose']:
            orient = waypoint['pose']['orientation']
            msg.pose.pose.orientation.x = orient.get('x', 0.0)
            msg.pose.pose.orientation.y = orient.get('y', 0.0)
            msg.pose.pose.orientation.z = orient.get('z', 0.0)
            msg.pose.pose.orientation.w = orient.get('w', 1.0)
        else:
            # Default orientation (no rotation)
            msg.pose.pose.orientation.w = 1.0
            self.get_logger().warning('No orientation information found, using default')
        
        # Set covariance (a simple diagonal covariance)
        msg.pose.covariance[0] = 0.25  # x variance
        msg.pose.covariance[7] = 0.25  # y variance
        msg.pose.covariance[35] = 0.06853891945200942  # yaw variance
        
        self.get_logger().info(f'Publishing initial pose at: x={msg.pose.pose.position.x}, y={msg.pose.pose.position.y}')
        self.initial_pose_pub.publish(msg)
        
        # Publish a few times to ensure it's received
        for _ in range(3):
            time.sleep(0.5)
            self.initial_pose_pub.publish(msg)
        
        self.get_logger().info('Initial pose published successfully')

def main(args=None):
    rclpy.init(args=args)
    node = WaypointInitializer()
    rclpy.spin_once(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()