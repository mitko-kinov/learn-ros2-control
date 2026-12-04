# ros2_control

**The Learning Goals**
- Understand how ros2_control works and why to use it
- Set up a complete ros2_control pipeline for your robot
- Create a custom hardware interface
- Write a clean C++ hardware driver
- Find and configure existing ros2 controllers
- Create a custom controller
- Load controllers and hardware interfaces with the controller manager
- Use ros2_control for a mobile base and a robotic arm
- Use ros2_control with Gazebo
- Practice with an additional project
- Learn best practices right from the start

---

## Step-by-Step:

1. **Step 1: robot_description**
   - We create 2WD mobile robot as learning platform to expolore and learn how ros2_control works and how to use it

2. **Step 1.1: add in urdf --> mobile_base.ros2_control.xacro**
- In this file, we define the <ros2_control> tag, which describes how ROS 2 Control interfaces with our robot's hardware. We configure:
   - Name: Assign a name to our hardware component.
   - Type: Define the hardware component type (system, actuator, or sensor). For a typical mobile robot with multiple joints, we use system.
   - Hardware plugin: Specify the implementation responsible for communicating with the hardware. Initially, we can use a mock hardware plugin for simulation and testing. Later, we can replace it with a real hardware interface.
   - Joints: Define which robot joints are exposed to ros2_control.
   - Command interfaces: Specify which commands can be sent to each joint (e.g. velocity).
   - State interfaces: Specify which feedback values can be read from each joint (e.g. position and velocity).
   - In short: This configuration describes what hardware ros2_control manages and how controllers can communicate with that hardware.

3. **Step 3: **
   - ...

---
