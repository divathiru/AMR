#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseWithCovarianceStamped
import time

class InitialPoseSetter(Node):
    def __init__(self):
        super().__init__('initial_pose_setter')
        
        # Create publisher for /initialpose topic
        self.init_pose_pub = self.create_publisher(
            PoseWithCovarianceStamped,
            '/initialpose',
            10
        )
        
        # Wait longer to ensure Nav2 is fully initialized
        self.get_logger().info('Waiting for Nav2 to start...')
        time.sleep(5.0)
        
        # Set the initial pose
        self.set_initial_pose()
        
    def set_initial_pose(self):
        msg = PoseWithCovarianceStamped()
        
        # Set header
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'map'
        
        # Set pose (position and orientation) with the specified coordinates
        msg.pose.pose.position.x = -0.0056324005126953125
        msg.pose.pose.position.y = 0.013761013746261597
        msg.pose.pose.position.z = 0.0
        
        # Keep the same orientation as before (identity quaternion)
        msg.pose.pose.orientation.w = 1.0
        msg.pose.pose.orientation.x = 0.0
        msg.pose.pose.orientation.y = 0.0
        msg.pose.pose.orientation.z = 0.0
        
        # Set covariance (diagonal elements for x, y, and yaw)
        covariance = [0.0] * 36
        covariance[0] = 0.25  # x variance
        covariance[7] = 0.25  # y variance
        covariance[35] = 0.06853  # yaw variance
        msg.pose.covariance = covariance
        
        # Publish the message multiple times to ensure delivery
        self.get_logger().info('Publishing initial pose...')
        for _ in range(5):  # Publish multiple times
            self.init_pose_pub.publish(msg)
            time.sleep(0.2)  # Short delay between publishes
        self.get_logger().info('Initial pose published!')

def main(args=None):
    rclpy.init(args=args)
    node = InitialPoseSetter()
    
    try:
        # Spin for a few seconds to allow callbacks and logging
        rclpy.spin_once(node, timeout_sec=2.0)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()