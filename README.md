# Hive Description

> **Not ready.** Hive is a placeholder for a future robot. There is no physical Hive yet, the model is a simple box, and the robot launch runs on mock hardware only. Nothing here is tested on real hardware or ready to use. It exists to keep the repository structure in place.

URDF and drive geometry of the Hive robot. Placeholder model: a box chassis on four wheels.

## Files

- **urdf/robot.urdf.xacro**: The robot model, including the `ros2_control` block. Takes `hardware_plugin` as argument
- **config/drive.yaml**: Wheel joint names, wheel radius and wheel separation. Read by the URDF and by the drive controller
- **launch/description.launch.py**: Starts `robot_state_publisher`

## Variants

Another description package with the same three files can replace this one. Pass `description_package:=<name>` to the bringup and simulation launch files.
