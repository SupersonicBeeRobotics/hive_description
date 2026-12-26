"""Publish robot_description from this package or from a wrapper xacro (e.g. simulation)."""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    own_xacro = PathJoinSubstitution([FindPackageShare('hive_description'), 'urdf', 'robot.urdf.xacro'])
    xacro_file = LaunchConfiguration('xacro_file')
    robot_description = ParameterValue(
        Command([
            'xacro ', xacro_file,
            ' hardware_plugin:=', LaunchConfiguration('hardware_plugin'),
            ' description_xacro:=', own_xacro,
        ]),
        value_type=str,
    )
    return LaunchDescription([
        DeclareLaunchArgument('xacro_file', default_value=own_xacro,
                              description='Top-level xacro; a wrapper may include description_xacro'),
        DeclareLaunchArgument('hardware_plugin', default_value='mock_components/GenericSystem'),
        DeclareLaunchArgument('use_sim_time', default_value='false'),
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            parameters=[{
                'robot_description': robot_description,
                'use_sim_time': LaunchConfiguration('use_sim_time'),
            }],
        ),
    ])
