from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource

from gazebo_sim.launch_utils import PACKAGE_PATH

def generate_launch_description():
    start_world_launch_path = f"{PACKAGE_PATH}/launch/start_world.launch.py"
    start_world_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(start_world_launch_path)
    )
    spawn_model_launch_path = f"{PACKAGE_PATH}/launch/spawn_model.launch.py"
    spawn_model_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(spawn_model_launch_path)
    )
    start_bridge_launch_path = f"{PACKAGE_PATH}/launch/start_bridge.launch.py"
    start_bridge_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(start_bridge_launch_path)
    )
    return LaunchDescription([
        start_world_launch,
        spawn_model_launch,
        start_bridge_launch,
    ])
