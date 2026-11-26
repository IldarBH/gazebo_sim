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
ros2 launch gazebo_sim start_sim.launch.py
```

Following are the individual steps to run the simulation:

1. Start the Gazebo world (with GUI):
    ```bash
    ros2 launch gazebo_sim start_world.launch.py \
      world_sdf:=<path_to_sdf_file>
    ```
    `world_sdf` should be set to the path of the SDF world file you want to load. Default is `base_world.sdf` located in the `worlds` directory of the package.

2. Spawn a model into the world:
    ```bash
    ros2 launch gazebo_sim spawn_model.launch.py \
      model_urdf:=<path_to_urdf> \
      world_name:=<world_name> \
      model_name:=<model_name> \
      z:=<z_height>
    ```

3. Start the ROS-Gazebo bridge:
    ```bash
    ros2 launch gazebo_sim start_bridge.launch.py \
      model_urdf:=<path_to_urdf>
    ```