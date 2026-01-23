#!/usr/bin/env python3

import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import (
    IncludeLaunchDescription,
    TimerAction,
    ExecuteProcess
)
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():
    """Generate launch description for modified AMR system components."""
    
    # Get package directories
    amr_bringup_dir = get_package_share_directory('amr_bringup')
    
    # Define launch files and nodes with delays
    robot_launch = TimerAction(
        period=10.0,  # 10-second delay
        actions=[
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(amr_bringup_dir, 'launch', 'robot.launch.py')
                )
            )
        ]
    )
    
    # 1. Launch bringup1 from amr_bringup with 50-second delay
    bringup1_launch = TimerAction(
        period=60.0,  # 50-second delay as requested
        actions=[
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(amr_bringup_dir, 'launch', 'bringup2.launch.py')
                )
            )
        ]
    )
    
    # 2. Launch teleop with 20-second delay
    teleop_launch = TimerAction(
        period=30.0,  # 20-second delay
        actions=[
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(amr_bringup_dir, 'launch', 'teleop.launch.py')
                )
            )
        ]
    )
    
    # 3. Launch webserver_pub node after 30 seconds
    webserver_node = TimerAction(
        period=40.0,  # 30-second delay
        actions=[
            ExecuteProcess(
                cmd=['ros2', 'run', 'amr_web', 'webserver_pub'],
                name='webserver_pub',
                output='screen',
                shell=True,
                emulate_tty=True
            )
        ]
    )
    
    # 4. Launch camera node after 40 seconds
    camera_node = TimerAction(
        period=50.0,  # 40-second delay
        actions=[
            Node(
                package='amr_camera',
                executable='amr_camera_node',
                output='screen'
            )
        ]
    )

    # 5. Launch stop node with 60-second delay
    stop_node = TimerAction(
        period=110.0,  # 60-second delay
        actions=[
            Node(
                package='amr_bringup',  
                executable='stop',  
                name='stop',
                output='screen'
            )
        ]
    )
    
    # Create and return launch description
    return LaunchDescription([
        robot_launch,        # 10s
        teleop_launch,       # 20s
        webserver_node,      # 30s
        camera_node,         # 40s
        bringup1_launch,     # 50s
        stop_node            # 60s
    ])