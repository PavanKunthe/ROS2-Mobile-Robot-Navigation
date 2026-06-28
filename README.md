# ROS2 Mobile Robot Navigation System

This project is a ROS2-based robotics simulation framework built using Python and Gazebo Harmonic. It models an autonomous, 4-wheel skid-steer robot capable of navigating through a virtual environment.

## Features
- **Custom ROS2 Python Package**: Built from scratch using `ament_python`.
- **Publisher/Subscriber Architecture**: Uses `geometry_msgs/Twist` to control robot velocities via the `/cmd_vel` topic.
- **Gazebo Harmonic Integration**: Custom `.sdf` world spawning a 4-wheel robot using the `DiffDrive` physics plugin.
- **Middleware Bridging**: Utilizes `ros_gz_bridge` to seamlessly connect ROS2 topics with Gazebo's transport layer.
- **Orchestrated Launch Files**: Automated startup of the simulation, bridge, and nodes.

## Technologies Used
- Ubuntu 24.04
- ROS2 Jazzy
- Gazebo Harmonic
- Python 3

## How to Run

### Autonomous Navigation
Starts Gazebo, bridges the topics, and runs the autonomous navigation node:
```bash
ros2 launch robot_navigation navigation.launch.py
```

### Keyboard Teleoperation
Starts Gazebo and the bridge, allowing manual control using `teleop_twist_keyboard`:
```bash
# Terminal 1: Launch the world
ros2 launch robot_navigation teleop.launch.py

# Terminal 2: Run teleop
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```
