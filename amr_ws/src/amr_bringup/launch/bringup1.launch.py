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
    """Generate launch description for AMR system components."""
    
    # Get package directories
    amr_bringup_dir = get_package_share_directory('amr_bringup')
    amr_navigation_dir = get_package_share_directory('amr_navigation')
    
    # Define launch files and nodes with delays
    
    # 1. Launch robot from amr_bringup
    robot_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(amr_bringup_dir, 'launch', 'robot.launch.py')
        )
    )
    
    # 2. Launch amr_navigation launch file 
    navigation_launch = TimerAction(
        period=15.0,
        actions=[
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(amr_navigation_dir, 'launch', 'amr_navigation.launch.py')
                )
            )
        ]
    )
    

    
    # 4. Launch waypoint_follower node after pose1
    waypoint_follower_node = TimerAction(
        period=35.0,
        actions=[
            Node(
                package='amr_navigation',
                executable='waypoint_follower',
                name='waypoint_follower',
                output='screen'
            )
        ]
    )
    
    # Create and return launch description
    return LaunchDescription([
        navigation_launch,
        waypoint_follower_node
    ])