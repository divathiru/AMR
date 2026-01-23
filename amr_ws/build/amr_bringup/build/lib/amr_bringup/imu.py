#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import Imu
from std_msgs.msg import Header
from geometry_msgs.msg import Vector3, Quaternion
import math
import time
import sys
import numpy as np
from transforms3d.euler import euler2quat
import qwiic_lsm6dso

class LSM6DSODriver(Node):
    def __init__(self):
        super().__init__("lsm6dso_driver")
        
        # Declare parameters
        self.declare_parameter('frame_id', 'base_footprint')
        self.declare_parameter('topic_name', '/imu/out')
        self.declare_parameter('update_rate', 100.0)  # Hz
        self.declare_parameter('calibration_samples', 100)
        self.declare_parameter('calibrate_on_start', True)
        
        # Get parameters
        self.frame_id = self.get_parameter('frame_id').value
        topic_name = self.get_parameter('topic_name').value
        update_rate = self.get_parameter('update_rate').value
        self.calibration_samples = self.get_parameter('calibration_samples').value
        calibrate_on_start = self.get_parameter('calibrate_on_start').value
        
        # Initialize IMU sensor
        self.is_connected = False
        self.init_imu()
        
        # Initialize variables for orientation estimation
        self.last_time = self.get_clock().now()
        self.yaw = 0.0
        self.roll = 0.0
        self.pitch = 0.0
        self.gyro_bias_x = 0.0
        self.gyro_bias_y = 0.0
        self.gyro_bias_z = 0.0
        
        # ROS2 IMU publisher
        self.imu_pub = self.create_publisher(
            Imu, 
            topic_name, 
            qos_profile=qos_profile_sensor_data
        )
        
        # Setup timer for IMU data publishing
        period_ns = 1.0 / update_rate
        self.timer = self.create_timer(period_ns, self.timer_callback)
        
        # Calibrate gyroscope if requested
        if calibrate_on_start and self.is_connected:
            self.calibrate_gyro()
        
        self.get_logger().info(f"LSM6DSO IMU driver started. Publishing to {topic_name} at {update_rate} Hz")
    
    def init_imu(self):
        """Initialize the LSM6DSO IMU sensor"""
        try:
            self.my_imu = qwiic_lsm6dso.QwiicLSM6DSO()
            
            if not self.my_imu.is_connected():
                self.get_logger().error("LSM6DSO IMU not connected. Check wiring.")
                self.is_connected = False
                return
            
            self.my_imu.begin()
            self.is_connected = True
            self.get_logger().info("LSM6DSO IMU initialized successfully")
        
        except Exception as e:
            self.get_logger().error(f"Failed to initialize IMU: {e}")
            self.is_connected = False
    
    def calibrate_gyro(self):
        """Calibrate gyroscope by averaging readings at rest"""
        sum_gyro_x = 0.0
        sum_gyro_y = 0.0
        sum_gyro_z = 0.0
        
        self.get_logger().info("Starting gyroscope calibration. Keep the robot still...")
        
        for i in range(self.calibration_samples):
            _, _, _, gyrX, gyrY, gyrZ = self.my_imu.read_float_accel_gyro_all()
            sum_gyro_x += gyrX
            sum_gyro_y += gyrY
            sum_gyro_z += gyrZ
            
            # Show progress periodically
            if (i+1) % 20 == 0:
                self.get_logger().info(f"Calibration: {i+1}/{self.calibration_samples} samples collected")
                
            time.sleep(0.01)  # Short delay between samples
        
        # Calculate average biases
        self.gyro_bias_x = sum_gyro_x / self.calibration_samples
        self.gyro_bias_y = sum_gyro_y / self.calibration_samples
        self.gyro_bias_z = sum_gyro_z / self.calibration_samples
        
        self.get_logger().info(f"Gyro biases - X: {self.gyro_bias_x:.6f}, Y: {self.gyro_bias_y:.6f}, Z: {self.gyro_bias_z:.6f}")
    
    def estimate_orientation(self, acc_x, acc_y, acc_z, gyro_x, gyro_y, gyro_z, dt):
        """Estimate orientation using complementary filter"""
        # Calculate roll and pitch from accelerometer (in radians)
        accel_roll = math.atan2(acc_y, acc_z)
        accel_pitch = math.atan2(-acc_x, math.sqrt(acc_y*acc_y + acc_z*acc_z))
        
        # Convert gyro values from deg/s to rad/s
        gyro_x_rad = math.radians(gyro_x)
        gyro_y_rad = math.radians(gyro_y)
        gyro_z_rad = math.radians(gyro_z)
        
        # Complementary filter
        # - Time constant of 0.98 gives more weight to gyro for short-term changes
        # - Accelerometer data corrects drift over time
        alpha = 0.98
        self.roll = alpha * (self.roll + gyro_x_rad * dt) + (1 - alpha) * accel_roll
        self.pitch = alpha * (self.pitch + gyro_y_rad * dt) + (1 - alpha) * accel_pitch
        self.yaw += gyro_z_rad * dt  # Yaw can only be estimated from gyro integration
        
        # Normalize yaw to keep it between -π and π
        self.yaw = ((self.yaw + math.pi) % (2 * math.pi)) - math.pi
        
        # Convert to quaternion
        return euler2quat(self.roll, self.pitch, self.yaw, 'rxyz')
    
    def timer_callback(self):
        """Read IMU data and publish to ROS2"""
        try:
            if not self.is_connected:
                self.init_imu()
                return
            
            # Get current time and calculate time delta
            current_time = self.get_clock().now()
            dt = (current_time - self.last_time).nanoseconds / 1e9  # convert to seconds
            self.last_time = current_time
            
            # Read raw IMU data
            acc_x, acc_y, acc_z, gyro_x, gyro_y, gyro_z = self.my_imu.read_float_accel_gyro_all()
            
            # Apply bias correction to gyro readings
            gyro_x_corrected = gyro_x - self.gyro_bias_x
            gyro_y_corrected = gyro_y - self.gyro_bias_y
            gyro_z_corrected = gyro_z - self.gyro_bias_z
            
            # Estimate orientation
            quat = self.estimate_orientation(acc_x, acc_y, acc_z, 
                                            gyro_x_corrected, gyro_y_corrected, gyro_z_corrected, 
                                            dt)
            
            # Create and publish IMU message
            imu_msg = Imu()
            
            # Header
            imu_msg.header.stamp = current_time.to_msg()
            imu_msg.header.frame_id = self.frame_id
            
            # Orientation (from quaternion)
            imu_msg.orientation.w = quat[0]  # w
            imu_msg.orientation.x = quat[1]  # x
            imu_msg.orientation.y = quat[2]  # y
            imu_msg.orientation.z = quat[3]  # z
            
            # Angular velocity (in rad/sec)
            imu_msg.angular_velocity.x = math.radians(gyro_x_corrected)
            imu_msg.angular_velocity.y = math.radians(gyro_y_corrected)
            imu_msg.angular_velocity.z = math.radians(gyro_z_corrected)
            
            # Linear acceleration (in m/s^2)
            # Convert from g's to m/s^2 (1g = 9.80665 m/s^2)
            gravity = 9.80665
            imu_msg.linear_acceleration.x = acc_x * gravity
            imu_msg.linear_acceleration.y = acc_y * gravity
            imu_msg.linear_acceleration.z = acc_z * gravity
            
            # Set default covariance (diagonal elements only)
            orientation_cov = [-1.0] * 9  # -1 indicates covariance unknown
            angular_vel_cov = [0.0001] * 9  # Small covariance on diagonal
            linear_accel_cov = [0.0001] * 9  # Small covariance on diagonal
            
            # Set diagonal elements
            for i in range(3):
                angular_vel_cov[i*4] = 0.0001  # Diagonal elements: 0, 4, 8
                linear_accel_cov[i*4] = 0.0001  # Diagonal elements: 0, 4, 8
            
            imu_msg.orientation_covariance = orientation_cov
            imu_msg.angular_velocity_covariance = angular_vel_cov
            imu_msg.linear_acceleration_covariance = linear_accel_cov
            
            # Publish IMU message
            self.imu_pub.publish(imu_msg)
            
        except Exception as e:
            self.get_logger().error(f"Error reading IMU data: {e}")
            self.is_connected = False

def main(args=None):
    rclpy.init(args=args)
    
    lsm6dso_driver = LSM6DSODriver()
    
    try:
        rclpy.spin(lsm6dso_driver)
    except KeyboardInterrupt:
        pass
    finally:
        lsm6dso_driver.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()