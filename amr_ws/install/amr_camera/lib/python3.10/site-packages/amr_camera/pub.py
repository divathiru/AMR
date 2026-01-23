#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
import numpy as np
from rclpy.qos import QoSProfile, QoSReliabilityPolicy, QoSDurabilityPolicy
from rclpy.duration import Duration

# Import picamera2 for Camera 3 support
from picamera2 import Picamera2

class LowLatencyCameraNode(Node):
    def __init__(self):
        super().__init__('low_latency_camera_node')
        
        # Correct QoS profile with Duration object
        self.qos_profile = QoSProfile(
            depth=1,
            reliability=QoSReliabilityPolicy.BEST_EFFORT,
            durability=QoSDurabilityPolicy.VOLATILE,
            lifespan=Duration(seconds=0)
        )
        
        # ROS2 Publisher
        self.bridge = CvBridge()
        self.publisher = self.create_publisher(
            Image,
            '/camera/image_raw',
            qos_profile=self.qos_profile
        )
        
        # Camera Setup using picamera2
        self.picam2 = Picamera2()
        
        # Configure for low latency
        config = self.picam2.create_video_configuration(
            main={"size": (320, 240), "format": "RGB888"},
            controls={"FrameRate": 15}
        )
        self.picam2.configure(config)
        
        # Start the camera
        self.picam2.start()
        
        # Pre-allocate frame buffer
        self.frame = np.empty((240, 320, 3), dtype=np.uint8)
        
        # Publishing timer (15Hz)
        self.timer = self.create_timer(0.066, self.publish_frame)

    def publish_frame(self):
        try:
            # Capture frame from picamera2
            self.frame = self.picam2.capture_array()
            
            # Convert to BGR for ROS (picamera2 gives RGB by default)
            self.frame = cv2.cvtColor(self.frame, cv2.COLOR_RGB2BGR)
            
            # Create and publish ROS message
            ros_image = self.bridge.cv2_to_imgmsg(self.frame, "bgr8")
            ros_image.header.stamp = self.get_clock().now().to_msg()
            ros_image.header.frame_id = "camera_optical_frame"
            self.publisher.publish(ros_image)
        except Exception as e:
            self.get_logger().error(f"Publish error: {str(e)}", throttle_duration_sec=1)

    def destroy_node(self):
        self.picam2.stop()
        self.get_logger().info("Camera resources released")
        super().destroy_node()

def main(args=None):
    rclpy.init(args=args)
    node = LowLatencyCameraNode()
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()