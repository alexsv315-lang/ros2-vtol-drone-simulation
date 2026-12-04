from launch_ros.actions import Node
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch.conditions import IfCondition, UnlessCondition
import xacro
import os
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():

    # ── Rutas ──────────────────────────────────────────────────────────────
    share_dir       = get_package_share_directory('drone_tarea_description')
    xacro_file      = os.path.join(share_dir, 'urdf', 'drone_tarea.xacro')
    rviz_config_file = os.path.join(share_dir, 'config', 'display.rviz')

    # Procesar el xacro y obtener el URDF como string
    robot_description_config = xacro.process_file(xacro_file)
    robot_urdf = robot_description_config.toxml()

    # ── Argumento GUI (sliders) ────────────────────────────────────────────
    # gui:=True  → joint_state_publisher_GUI  (con sliders)  ← default
    # gui:=False → joint_state_publisher      (sin sliders)
    gui_arg = DeclareLaunchArgument(
        name='gui',
        default_value='True',
        description='Abrir la ventana de sliders para mover las helices (True/False)'
    )
    show_gui = LaunchConfiguration('gui')

    # ── Nodos ──────────────────────────────────────────────────────────────

    # Publica la descripción del robot en el topic /robot_description
    robot_state_publisher_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        name='robot_state_publisher',
        output='screen',
        parameters=[
            {'robot_description': robot_urdf}
        ]
    )

    # Sin GUI: publica estados de joints con valores por defecto (sin sliders)
    joint_state_publisher_node = Node(
        condition=UnlessCondition(show_gui),
        package='joint_state_publisher',
        executable='joint_state_publisher',
        name='joint_state_publisher',
        output='screen'
    )

    # Con GUI: abre ventana con un slider por cada joint → mueve las hélices
    joint_state_publisher_gui_node = Node(
        condition=IfCondition(show_gui),
        package='joint_state_publisher_gui',
        executable='joint_state_publisher_gui',
        name='joint_state_publisher_gui',
        output='screen'
    )

    # RViz2 con la configuración del paquete
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        name='rviz2',
        arguments=['-d', rviz_config_file],
        output='screen'
    )

    # ── LaunchDescription ─────────────────────────────────────────────────
    return LaunchDescription([
        gui_arg,
        robot_state_publisher_node,
        joint_state_publisher_node,      # activo solo si gui:=False
        joint_state_publisher_gui_node,  # activo solo si gui:=True  ← default
        rviz_node,
    ])
