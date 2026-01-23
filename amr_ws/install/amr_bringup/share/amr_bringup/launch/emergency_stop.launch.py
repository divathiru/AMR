from launch import LaunchDescription
from launch_ros.actions import Node
from launch.substitutions import LaunchConfiguration
from launch.actions import DeclareLaunchArgument

def generate_launch_description():
    # Launch arguments
    joy_button_index = LaunchConfiguration('joy_button_index', default='0')
    cmd_vel_topic = LaunchConfiguration('cmd_vel_topic', default='/cmd_vel')
    joy_topic = LaunchConfiguration('joy_topic', default='/joy')
    emergency_topic = LaunchConfiguration('emergency_topic', default='/emergency_stop')

    # Declare launch arguments
    declare_joy_button_index = DeclareLaunchArgument(
        'joy_button_index',
        default_value='0',
        description='Index of the emergency stop button on the joystick (default: Button A)')
        
    declare_cmd_vel_topic = DeclareLaunchArgument(
        'cmd_vel_topic',
        default_value='/cmd_vel',
        description='Topic for publishing velocity commands')
        
    declare_joy_topic = DeclareLaunchArgument(
        'joy_topic',
        default_value='/joy',
        description='Joystick input topic')
        
    declare_emergency_topic = DeclareLaunchArgument(
        'emergency_topic',
        default_value='/emergency_stop',
        description='Topic for publishing emergency stop status')

    # Emergency stop node
    emergency_stop_node = Node(
        package='amr_bringup',
        executable='stop',
        name='emergency_stop',
        parameters=[{
            'joy_button_index': joy_button_index,
            'cmd_vel_topic': cmd_vel_topic,
            'joy_topic': joy_topic,
            'emergency_topic': emergency_topic
        }],
        output='screen'
    )

    return LaunchDescription([
        declare_joy_button_index,
        declare_cmd_vel_topic,
        declare_joy_topic,
        declare_emergency_topic,
        emergency_stop_node
    ])