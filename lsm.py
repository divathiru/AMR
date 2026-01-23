import rclpy
from rclpy.node import Node
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped
import math
import time
import sys

from tf_transformations import quaternion_from_euler
import qwiic_lsm6dso

class IMUTFBroadcaster(Node):
    def __init__(self):
        super().__init__('imu_tf_broadcaster')
        self.br = TransformBroadcaster(self)
        self.timer = self.create_timer(0.1, self.timer_callback)  # 10 Hz
        self.last_time = time.time()
        self.yaw = 0.0  # integrated yaw
        
        # Add gyro bias calibration
        self.gyro_bias_z = 0.0
        self.calibration_samples = 100
        
        self.my_imu = qwiic_lsm6dso.QwiicLSM6DSO()
        if not self.my_imu.is_connected():
            self.get_logger().error("IMU not connected. Exiting.")
            rclpy.shutdown()
            sys.exit(1)

        self.my_imu.begin()
        self.get_logger().info("IMU initialized. Calibrating gyroscope...")
        self.calibrate_gyro()
        self.get_logger().info(f"Gyro calibration complete. Bias Z: {self.gyro_bias_z}")
        self.get_logger().info("TF broadcaster ready.")

    def calibrate_gyro(self):
        """Calibrate gyroscope by averaging readings at rest"""
        sum_gyro_z = 0.0
        for _ in range(self.calibration_samples):
            _, _, _, _, _, gyrZ = self.my_imu.read_float_accel_gyro_all()
            sum_gyro_z += gyrZ
            time.sleep(0.01)  # Short delay between samples
            
        self.gyro_bias_z = sum_gyro_z / self.calibration_samples

    def timer_callback(self):
        try:
            # Time delta
            current_time = time.time()
            dt = current_time - self.last_time
            self.last_time = current_time

            # Read IMU data
            accX, accY, accZ, gyrX, gyrY, gyrZ = self.my_imu.read_float_accel_gyro_all()
            
            # Remove bias from gyro reading
            gyrZ_corrected = gyrZ - self.gyro_bias_z
            
            # Apply scale factor correction (adjust based on experimental results)
            scale_factor = 2.0  # Adjust this value based on testing
            gyrZ_corrected *= scale_factor
            
            # Estimate roll and pitch from accelerometer
            roll = math.atan2(accY, accZ)
            pitch = math.atan2(-accX, math.sqrt(accY**2 + accZ**2))

            # Integrate corrected gyro Z to get yaw (in radians)
            self.yaw += math.radians(gyrZ_corrected) * dt
            
            # Normalize yaw to keep it between -π and π
            self.yaw = ((self.yaw + math.pi) % (2 * math.pi)) - math.pi

            quat = quaternion_from_euler(roll, pitch, self.yaw)

            t = TransformStamped()
            t.header.stamp = self.get_clock().now().to_msg()
            t.header.frame_id = 'base_link'
            t.child_frame_id = 'imu_link'

            t.transform.translation.x = 0.0
            t.transform.translation.y = 0.0
            t.transform.translation.z = 0.0

            t.transform.rotation.x = quat[0]
            t.transform.rotation.y = quat[1]
            t.transform.rotation.z = quat[2]
            t.transform.rotation.w = quat[3]

            self.br.sendTransform(t)

        except Exception as e:
            self.get_logger().error(f"Failed to read IMU data or broadcast TF: {e}")

def main():
    rclpy.init()
    node = IMUTFBroadcaster()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()