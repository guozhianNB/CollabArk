"""Launch the local world, ROS bridge and optional visualization."""
import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, SetEnvironmentVariable
from launch.conditions import IfCondition
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PythonExpression
from launch_ros.actions import Node


def generate_launch_description():
    share = get_package_share_directory("collabark_sim")
    gz_share = get_package_share_directory("ros_gz_sim")
    gui = LaunchConfiguration("gui")
    world = LaunchConfiguration("world")
    resource_path = os.pathsep.join(
        filter(None, [os.path.join(share, "models"), os.environ.get("GZ_SIM_RESOURCE_PATH")])
    )
    return LaunchDescription([
        DeclareLaunchArgument("gui", default_value="true"),
        DeclareLaunchArgument("rviz", default_value="true"),
        DeclareLaunchArgument("world", default_value=os.path.join(share, "worlds", "arena.sdf")),
        SetEnvironmentVariable("GZ_SIM_RESOURCE_PATH", resource_path),
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(os.path.join(gz_share, "launch", "gz_sim.launch.py")),
            launch_arguments={
                "gz_args": [PythonExpression(["'-r ' if '", gui, "'.lower() == 'true' else '-r -s '"]), world],
                "on_exit_shutdown": "true",
            }.items(),
        ),
        Node(
            package="ros_gz_bridge", executable="parameter_bridge",
            parameters=[{"config_file": os.path.join(share, "config", "bridge.yaml"),
                         "use_sim_time": True}],
            output="screen",
        ),
        Node(
            package="tf2_ros", executable="static_transform_publisher",
            arguments=["--x", "0.10", "--y", "0", "--z", "0.075",
                       "--roll", "0", "--pitch", "0", "--yaw", "0",
                       "--frame-id", "leader/base_link",
                       "--child-frame-id", "leader/camera_link"],
            parameters=[{"use_sim_time": True}],
        ),
        Node(
            package="tf2_ros", executable="static_transform_publisher",
            arguments=["--roll", "-1.57079632679", "--pitch", "0",
                       "--yaw", "-1.57079632679",
                       "--frame-id", "leader/camera_link",
                       "--child-frame-id", "leader/camera_optical_frame"],
            parameters=[{"use_sim_time": True}],
        ),
        Node(
            package="rviz2", executable="rviz2",
            arguments=["-d", os.path.join(share, "config", "view.rviz")],
            parameters=[{"use_sim_time": True}],
            condition=IfCondition(LaunchConfiguration("rviz")),
        ),
    ])
