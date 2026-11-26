from gazebo_sim.launch_utils import PACKAGE_PATH
from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, LogInfo
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

DEFAULT_URDF_MODEL = 'base_model.urdf'
DEFAULT_MODEL_PATH = f"{PACKAGE_PATH}/models/{DEFAULT_URDF_MODEL}"

def generate_launch_description():
    urdf_file = LaunchConfiguration('model_urdf')
    world_name = LaunchConfiguration('world_name')
    model_name = LaunchConfiguration('model_name')
    pose_x = LaunchConfiguration('x')
    pose_y = LaunchConfiguration('y')
    pose_z = LaunchConfiguration('z')
    pose_roll = LaunchConfiguration('R')
    pose_pitch = LaunchConfiguration('P')
    pose_yaw = LaunchConfiguration('Y')

    return LaunchDescription([
        DeclareLaunchArgument(
            name='model_urdf', 
            default_value=DEFAULT_MODEL_PATH, 
            description='Path to the URDF model file'
        ),
        DeclareLaunchArgument(
            name='world_name', 
            default_value='base_world', 
            description='World name to spawn the model in'
        ),
        DeclareLaunchArgument(
            name='model_name', 
            default_value='default_robot', 
            description='Name of the spawned model'
        ),
        DeclareLaunchArgument(
            name='x', 
            default_value='0.0', 
            description='X position to spawn the model at'
        ),
        DeclareLaunchArgument(
            name='y', 
            default_value='0.0', 
            description='Y position to spawn the model at'
        ),
        DeclareLaunchArgument(
            name='z', 
            default_value='0.1', 
            description='Z height to spawn the model at'
        ),
        DeclareLaunchArgument(
            name='R', 
            default_value='0.0', 
            description='Roll angle to spawn the model at'
        ),
        DeclareLaunchArgument(
            name='P', 
            default_value='0.0', 
            description='Pitch angle to spawn the model at'
        ),
        DeclareLaunchArgument(
            name='Y', 
            default_value='0.0', 
            description='Yaw angle to spawn the model at'
        ),
        Node(
            package='ros_gz_sim',
            executable='create',
            arguments=['--file', urdf_file, 
                    '--world', world_name,
                    '--name', model_name,
                    '--x', pose_x,
                    '--y', pose_y,
                    '--z', pose_z,
                    '--R', pose_roll,
                    '--P', pose_pitch,
                    '--Y', pose_yaw],
            output='screen'
        ),
        LogInfo(msg=[
            "Spawning model with parameters:", 
            "\nName: " , model_name, 
            "\nWorld: ", world_name, 
            "\nFile: ", urdf_file, 
            "\nx: ", pose_x, ", y: ", pose_y, ", z: ", pose_z,
            "\nroll: ", pose_roll, ", pitch: ", pose_pitch, ", yaw: ", pose_yaw
        ])
    ])
