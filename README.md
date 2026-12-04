# Gazebo Simulation Package

```bash
git clone https://github.com/IldarBH/gazebo_sim.git
```

## Building the Package

1. Build the package:
```bash
colcon build --packages-select gazebo_sim
```

2. Source the setup file:
```bash
source install/setup.bash
```

## Running the Simulation

Start all components:
```bash
ros2 launch gazebo_sim start_sim.launch.py \
  world_sdf:=<path_to_sdf_file> \
  model_urdf:=<path_to_urdf> \
  world_name:=<world_name> \
  model_name:=<model_name> \
  x:=<x_position> \
  y:=<y_position> \
  z:=<z_position> \
  R:=<roll_angle> \
  P:=<pitch_angle> \
  Y:=<yaw_angle> \
  bridge_config:=<path_to_yaml> \
```

Use `-s` to see details.

Following are the individual steps to run the simulation:

1. Start the Gazebo world (with GUI):
    ```bash
    ros2 launch gazebo_sim start_world.launch.py \
      world_sdf:=<path_to_sdf_file>
    ```
    Use `-s` to see details.

2. Spawn a model into the world:
    ```bash
    ros2 launch gazebo_sim spawn_model.launch.py \
      model_urdf:=<path_to_urdf> \
      world_name:=<world_name> \
      model_name:=<model_name> \
      x:=<x_position> \
      y:=<y_position> \
      z:=<z_position> \
      R:=<roll_angle> \
      P:=<pitch_angle> \
      Y:=<yaw_angle>
    ```
    Use `-s` to see details.

3. Start the ROS-Gazebo bridge:
    ```bash
    ros2 launch gazebo_sim start_bridge.launch.py \
      model_urdf:=<path_to_urdf> \
      bridge_config:=<path_to_yaml>
    ```
    Use `-s` to see details.