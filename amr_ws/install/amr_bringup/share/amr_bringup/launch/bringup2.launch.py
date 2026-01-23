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
    
    # 2. Launch amr_navigation2 launch file 
    navigation_launch = TimerAction(
        period=15.0,
        actions=[
            IncludeLaunchDescription(
                PythonLaunchDescriptionSource(
                    os.path.join(amr_navigation_dir, 'launch', 'amr_navigation2.launch.py')
                )
            )
        ]
    )
    

    
    # 4. Launch waypoint_follower2 node after pose2
    waypoint_follower2_node = TimerAction(
        period=45.0,
        actions=[
            Node(
                package='amr_navigation',
                executable='waypoint_follower2',
                name='waypoint_follower2',
                output='screen'
            )
        ]
    )
    
    # Create and return launch description
    return LaunchDescription([
        robot_launch,
        navigation_launch,
        waypoint_follower2_node
    ])