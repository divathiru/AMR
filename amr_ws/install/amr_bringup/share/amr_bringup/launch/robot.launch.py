from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration, Command
from launch.actions import DeclareLaunchArgument
import os
from ament_index_python.packages import get_package_share_directory
import xacro
def generate_launch_description():
    
    # Package directories
    description_pkg_share = get_package_share_directory('amr_bringup')
    
    # URDF file path
    xacro_file = os.path.join(description_pkg_share, 'urdf', 'robot.xacro')
    robot_description_config = xacro.process_file(xacro_file)
    robot_urdf = robot_description_config.toxml()

    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        parameters=[{'robot_description': robot_urdf}],
        output='screen'
    )
    # Robot state publisher parameters

    


    

    

    


    # YLidar X4 Pro node
    lidar_node = Node(
        package='ydlidar_ros2_driver',
        executable='ydlidar_ros2_driver_node',
        name='ydlidar_ros2_driver_node',
        output='screen',
        parameters=[{
            'port': "/dev/lidar",
            'frame_id': "lidar_link",
            'ignore_array': '',
            'baudrate': 128000,
            'lidar_type': 1,
            'device_type': 0,
            'sample_rate': 5,
            'abnormal_check_count': 4,
            'fixed_resolution': True,
            'reversion': True,
            'inverted': True,
            'auto_reconnect': True,
            'isSingleChannel': True,
            'intensity': False,
            'support_motor_dtr': False,
            'angle_max': 180.0,
            'angle_min': -180.0,
            'range_max': 12.0,
            'range_min': 0.1,
            'frequency': 5.0,
            'invalid_range_is_inf': False
        }]
    )
    
    # Static transform publisher for LiDAR
    # Note: This is a fallback in case the URDF doesn't load properly
    lidar_transform_node = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='lidar_transform_publisher',
        arguments=['0.16', '0', '0.05', '0', '0', '0', 'base_link', 'lidar_link']
    )
    imu_node = Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            name='static_tf_base_to_imu',
            arguments=['0', '0', '0.1', '0', '0', '0', 'base_footprint', 'imu_link'],
            output='screen'
    )
    joint_state_publisher_node = Node(
    package='joint_state_publisher',
    executable='joint_state_publisher',
    name='joint_state_publisher',
    parameters=[{'use_sim_time': False}]
    )
    camera_node= Node(
        package='amr_camera',
        executable='amr_camera_node',
        output='screen'
    )
    control_node= Node(
        package='amr_bringup',
        executable='imucontrol',
    )
    diff_node= Node(
        package='amr_bringup',
        executable='diff',
    )
    imus_node= Node(
        package='amr_bringup',
        executable='imu',
    )
    robot_localization = Node(
        package="robot_localization",
        executable="ekf_node",
        name="ekf_filter_node",
        output="screen",
        parameters=[os.path.join(get_package_share_directory("amr_bringup"), "config", "ekf.yaml")],
    )
    madgwick_filter_node = Node(
        package='imu_filter_madgwick',
        executable='imu_filter_madgwick_node',
        name='imu_filter',
        output='screen',
        parameters=[{
            'use_mag': False,               # Set to True if you have magnetometer data
            'publish_tf': True,             # Publish the transform from base to IMU frame
            'world_frame': 'enu',           # Options: enu, ned, or nwu
            'fixed_frame': 'odom',          # The fixed/reference frame
            'use_sim_time': False,          # Set to True if using simulation time
            'gain': 0.05,                    # Algorithm gain (default: 0.1)
            'zeta': 0.0,                    # Gyro drift compensation (default: 0.0)
            'mag_bias_x': 0.0,              # Magnetometer bias compensation
            'mag_bias_y': 0.0,
            'mag_bias_z': 0.0,
            'orientation_stddev': 0.01,     # Standard deviation of orientation estimate
            # IMU message topics
            'imu_topic': '/imu/out',   # Raw IMU input topic
            'mag_topic': '/imu/out',        # Magnetometer input topic (if using magnetometer)
            'output_topic': '/imu/data'     # Filtered IMU output topic
        }]
    )

    return LaunchDescription([
        robot_state_publisher_node,
        lidar_node,
        #lidar_transform_node,
        joint_state_publisher_node,
        #camera_node,
        diff_node,
        control_node,
        #robot_localization,
        #madgwick_filter_node,
        #imus_node

        
    ])
