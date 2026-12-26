# hive_description

URDF, meshes and drive geometry of the Hive robot. Placeholder model: box chassis, four skid-steer wheels.

Own repository so that variants of a robot (a larger chassis, different sensors) can reuse
`hive_robot` and `hive_simulation` unchanged.

## Description contract

Any description package used with the Hive robot packages provides:

| Path | Content |
|---|---|
| `urdf/robot.urdf.xacro` | Entry point. Accepts `hardware_plugin`. Contains the `<ros2_control>` block. |
| `config/drive.yaml` | Wheel joint names, `wheel_radius`, `wheel_separation` as `/**` ROS parameters. Read by the URDF and by the drive controller. |
| `launch/description.launch.py` | `robot_state_publisher`. Arguments `xacro_file`, `hardware_plugin`, `use_sim_time`; passes `description_xacro` to wrappers. |

Select another description with `description_package:=<name>` on the robot and simulation launch files.
