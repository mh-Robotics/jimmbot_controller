from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, RegisterEventHandler
from launch.event_handlers import OnProcessExit
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    use_sim_time = LaunchConfiguration('use_sim_time')

    control_config = PathJoinSubstitution(
        [FindPackageShare('jimmbot_controller'), 'config', 'gz_control.yaml']
    )

    joint_state_spawner = Node(
        package='controller_manager',
        executable='spawner',
        name='spawner_joint_state_broadcaster',
        output='screen',
        arguments=[
            'joint_state_broadcaster',
            '--controller-manager', '/controller_manager',
            '--param-file', control_config,
        ],
        parameters=[{'use_sim_time': use_sim_time}],
    )

    velocity_spawner = Node(
        package='controller_manager',
        executable='spawner',
        name='spawner_jimmbot_velocity_controller',
        output='screen',
        arguments=[
            'jimmbot_velocity_controller',
            '--controller-manager', '/controller_manager',
            '--param-file', control_config,
        ],
        parameters=[{'use_sim_time': use_sim_time}],
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='true',
            description='Use simulation clock.',
        ),
        joint_state_spawner,
        RegisterEventHandler(
            OnProcessExit(
                target_action=joint_state_spawner,
                on_exit=[velocity_spawner],
            )
        ),
    ])