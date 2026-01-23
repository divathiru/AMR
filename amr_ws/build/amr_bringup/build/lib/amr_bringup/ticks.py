#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Int64
import serial
import threading
import time

class EncoderPublisher(Node):
    def __init__(self):
        super().__init__('encoder_publisher')
        
        # Declare parameters
        self.declare_parameter('serial_port', '/dev/ttyUSB0')
        self.declare_parameter('baud_rate', 115200)
        
        # Get parameters
        self.serial_port = self.get_parameter('serial_port').value
        self.baud_rate = self.get_parameter('baud_rate').value
        
        # Create publishers
        self.left_encoder_publisher = self.create_publisher(
            Int64, 
            'left_encoder_ticks', 
            10)
        self.right_encoder_publisher = self.create_publisher(
            Int64, 
            'right_encoder_ticks', 
            10)
        
        # Initialize serial connection
        try:
            self.serial_conn = serial.Serial(
                port=self.serial_port,
                baudrate=self.baud_rate,
                timeout=1.0
            )
            self.get_logger().info(f'Connected to Arduino on {self.serial_port}')
        except serial.SerialException as e:
            self.get_logger().error(f'Failed to connect to serial port: {e}')
            raise e
        
        # Start the serial reading thread
        self.stop_thread = False
        self.serial_thread = threading.Thread(target=self.read_serial)
        self.serial_thread.daemon = True
        self.serial_thread.start()
        
        self.get_logger().info('Encoder publisher node initialized')
    
    def read_serial(self):
        """Thread function to read serial data continuously"""
        while not self.stop_thread:
            try:
                if self.serial_conn.in_waiting > 0:
                    line = self.serial_conn.readline().decode('utf-8').strip()
                    
                    # Process the data if it's in the expected format
                    if line.startswith('encoder_data:'):
                        data_part = line.split('encoder_data:')[1]
                        left_ticks, right_ticks = map(int, data_part.split(','))
                        
                        # Create and publish messages
                        left_msg = Int64()
                        left_msg.data = left_ticks
                        
                        right_msg = Int64()
                        right_msg.data = right_ticks
                        
                        self.left_encoder_publisher.publish(left_msg)
                        self.right_encoder_publisher.publish(right_msg)
                        
                        self.get_logger().debug(f'Published: left={left_ticks}, right={right_ticks}')
            except Exception as e:
                self.get_logger().error(f'Error reading serial data: {e}')
                time.sleep(1.0)  # Wait a bit before trying again
    
    def destroy_node(self):
        """Clean up on node shutdown"""
        self.get_logger().info('Shutting down encoder publisher node')
        self.stop_thread = True
        if self.serial_thread.is_alive():
            self.serial_thread.join(timeout=1.0)
        
        if hasattr(self, 'serial_conn') and self.serial_conn.is_open:
            self.serial_conn.close()
            self.get_logger().info('Serial connection closed')
        
        super().destroy_node()

def main(args=None):
    rclpy.init(args=args)
    
    encoder_publisher = EncoderPublisher()
    
    try:
        rclpy.spin(encoder_publisher)
    except KeyboardInterrupt:
        pass
    finally:
        encoder_publisher.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()