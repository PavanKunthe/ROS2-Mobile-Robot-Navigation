from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare

def generate_launch_description():
    # Find the path to our custom single_robot.sdf world
    world_path = PathJoinSubstitution([
        FindPackageShare('robot_navigation'),
        'worlds',
        'single_robot.sdf'
    ])

    # Start Gazebo with the custom world
    gazebo_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([
            PathJoinSubstitution([
                FindPackageShare('ros_gz_sim'),
                'launch',
                'gz_sim.launch.py'
            ])
        ]),
        launch_arguments={'gz_args': ['-r ', world_path]}.items(),
    )

    # Bridge ROS2 /cmd_vel to Gazebo /model/vehicle_blue/cmd_vel
    bridge_node = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist',
            '/model/vehicle_blue/cmd_vel@geometry_msgs/msg/Twist]gz.msgs.Twist'
        ],
        remappings=[
            ('/model/vehicle_blue/cmd_vel', '/cmd_vel'),
        ],
        output='screen'
    )

    # Start our navigation node
    navigation_node = Node(
        package='robot_navigation',
        executable='navigation',
        name='navigation',
        output='screen'
    )

    return LaunchDescription([
        gazebo_launch,
        bridge_node,
        navigation_node
    ])
