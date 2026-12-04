from gazebo_sim.launch_utils import DEFAULT_BRIDGE_PATH, DEFAULT_MODEL_PATH

from pathlib import Path
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, Command
from launch_ros.actions import Node
from launch_ros.descriptions import ParameterValue

def generate_launch_description():
    urdf_file = LaunchConfiguration('model_urdf')
    bridge_config = LaunchConfiguration('bridge_config')
    robot_description_content = ParameterValue(Command(['cat ', urdf_file]), value_type=str)

    return LaunchDescription([
        DeclareLaunchArgument(
            name='model_urdf', 
            default_value=DEFAULT_MODEL_PATH,
            description='Path to the URDF model file'
        ),
        DeclareLaunchArgument(
            name='bridge_config',
            default_value=DEFAULT_BRIDGE_PATH,
            description='Path to the ros_gz_bridge YAML config file'
        ),
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[
                {
                    'robot_description': robot_description_content, 
                    'use_sim_time': True
                }
            ]
        ),
        Node(
            package='ros_gz_bridge',
            executable='parameter_bridge',
            parameters=[
                {
                    'config_file': bridge_config
                }
            ],
            output='screen'
        )
    ])
