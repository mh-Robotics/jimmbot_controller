from launch import LaunchDescription
from launch.substitutions import PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    teleop_config = PathJoinSubstitution(
        [FindPackageShare('jimmbot_controller'), 'config', 'teleop_razer_serval.yaml']
    )

    cmd_vel_topic = '/jimmbot_velocity_controller/cmd_vel'

    return LaunchDescription([
        Node(
            package='joy',
            executable='joy_node',
            name='joy_node',
            parameters=[teleop_config],
        ),
        Node(
            package='teleop_twist_joy',
            executable='teleop_node',
            name='teleop_twist_joy',
            parameters=[
                teleop_config,
                {
                    'publish_stamped_twist': True,
                    'frame': 'base_link',
                    'use_sim_time': True,
                },
            ],
            remappings=[('cmd_vel', cmd_vel_topic)],
        ),
    ])