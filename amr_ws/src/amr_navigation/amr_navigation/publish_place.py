#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy
import time
import sys

class PlacePublisher(Node):
    def __init__(self):
        super().__init__('place_publisher')
        
        # Create publisher with reliable QoS
        qos_profile = QoSProfile(
            reliability=ReliabilityPolicy.RELIABLE,
            durability=DurabilityPolicy.TRANSIENT_LOCAL,
            depth=10
        )
        
        self.publisher = self.create_publisher(
            String,
            '/place',
            qos_profile
        )
        
        self.get_logger().info('Place publisher started. Use: ros2 run [pkg] place_publisher.py [place_name]')

    def publish_place(self, place_name):
        # Create message
        msg = String()
        msg.data = place_name
        
        # Publish with a short delay to ensure subscriber is ready
        time.sleep(1.0)
        
        # Publish multiple times to increase chances of delivery
        for i in range(3):
            self.publisher.publish(msg)
            self.get_logger().info(f'Published place: {place_name} (attempt {i+1}/3)')
            time.sleep(0.5)
        
        self.get_logger().info(f'Finished publishing place: {place_name}')

def main(args=None):
    rclpy.init(args=args)
    
    node = PlacePublisher()
    
    # Check if place name was provided as argument
    if len(sys.argv) > 1:
        place_name = sys.argv[1]
        node.publish_place(place_name)
    else:
        node.get_logger().error('No place name provided. Usage: ros2 run [pkg] place_publisher.py [place_name]')
    
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()