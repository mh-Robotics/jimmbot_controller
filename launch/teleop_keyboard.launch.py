from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(
            package='teleop_twist_keyboard',
            executable='teleop_twist_keyboard',
            name='teleop',
            prefix='xterm -e',
            output='screen',
            parameters=[
                {
                    'stamped': True,
                    'frame_id': 'base_link',
                    'use_sim_time': True,
                }
            ],
            remappings=[('cmd_vel', '/jimmbot_velocity_controller/cmd_vel')],
        ),
    ])