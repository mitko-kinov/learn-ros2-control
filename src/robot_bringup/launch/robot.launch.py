import os

from ament_index_python.packages import get_package_share_path
from launch import LaunchDescription
from launch.substitutions import Command
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():

    # ------------------------------------------------------------------
    # 1. Locate the installed package folders
    # ------------------------------------------------------------------
    # get_package_share_path() returns <workspace>/install/<package>/share/<package>.
    # This is where files installed by each package (urdf/, rviz/, config/)
    # end up after "colcon build", so the packages must be built and sourced.
    robot_description_path = get_package_share_path('robot_description')
    robot_bringup_path = get_package_share_path('robot_bringup')

    # ------------------------------------------------------------------
    # 2. Build the full paths of the files used by this launch file
    # ------------------------------------------------------------------
    # Robot model, written in xacro (a templated version of URDF).
    urdf_path = os.path.join(robot_description_path, 'urdf', 'robot.urdf.xacro')

    # RViz2 configuration (displays, fixed frame, camera view).
    rviz_config_path = os.path.join(robot_description_path, 'rviz', 'urdf_config.rviz')

    # Controller parameters (YAML file read by the ros2_control controller manager).
    # Check that this file name matches the real one in robot_bringup/config/.
    controller_config_path = os.path.join(
        robot_bringup_path, 'config', 'robot_controllers.yaml')

    # ------------------------------------------------------------------
    # 3. Generate the robot description (URDF text) from the xacro file
    # ------------------------------------------------------------------
    # Command() runs "xacro <urdf_path>" when the launch starts and captures its
    # output, which is the complete URDF as text. The trailing space in 'xacro '
    # is required: the list items are concatenated, so without it the command
    # would be "xacro/path/to/file".
    # ParameterValue(..., value_type=str) tells ROS to keep the output as a plain
    # string and not to try to interpret it as another type (such as YAML).
    robot_description = ParameterValue(
        Command(['xacro ', urdf_path]), value_type=str)

    # ------------------------------------------------------------------
    # 4. Nodes
    # ------------------------------------------------------------------
    # Publishes the robot's TF tree and the /robot_description topic.
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        output='screen',
        parameters=[{'robot_description': robot_description}],
    )

    # Controller manager (ros2_control): loads and runs the controllers that
    # are defined in the YAML file.
    # The remap is required: the controller manager reads the robot model from
    # its private topic "~/robot_description", but robot_state_publisher
    # publishes it on "/robot_description". Without the remap the controller
    # manager never receives the model and waits for it forever.
    control_node = Node(
        package='controller_manager',
        executable='ros2_control_node',
        output='screen',
        parameters=[controller_config_path],
        remappings=[('~/robot_description', '/robot_description')],
    )

    # Spawners: each one asks the running controller manager to load and
    # activate one controller, and then exits.

    # Reads the joint states and publishes them on /joint_states.
    joint_state_broadcaster_spawner = Node(
        package='controller_manager',
        executable='spawner',
        output='screen',
        arguments=['joint_state_broadcaster',
                   '--controller-manager', '/controller_manager'],
    )

    # Drives the wheels from velocity commands (/cmd_vel).
    diff_drive_controller_spawner = Node(
        package='controller_manager',
        executable='spawner',
        output='screen',
        arguments=['diff_drive_controller',
                   '--controller-manager', '/controller_manager'],
    )

    # Opens RViz2 with the saved configuration.
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        output='screen',
        arguments=['-d', rviz_config_path],
    )

    return LaunchDescription([
        robot_state_publisher_node,
        control_node,
        joint_state_broadcaster_spawner,
        diff_drive_controller_spawner,
        rviz_node,
    ])