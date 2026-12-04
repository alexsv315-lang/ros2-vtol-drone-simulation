# VTOL Hybrid Drone: Fusion 360 CAD to ROS 2 & Gazebo Simulation

A ROS 2 (`ament_python`) robot description and simulation package for a custom VTOL (Vertical Take-Off and Landing) hybrid drone featuring fixed wings, tail stabilizers, and four vertical propulsion rotors. The 3D mechanical assembly was designed from scratch in **Autodesk Fusion 360** and exported into a modular Xacro/URDF model with STL meshes for visualization in **RViz2** and physics simulation in **Gazebo** (`ros_gz_bridge` & `ros2_control`).

| VTOL Drone Model in Gazebo | Active Rotor Control (`send_joints`) |
| :---: | :---: |
| ![VTOL Drone Model](docs/gazebo_drone.png) | ![Active Rotors](docs/gazebo_rotors_motion.png) |
| *Full Fusion 360 CAD assembly spawned in Gazebo* | *Propeller actuation via ROS 2 joint controllers* |

<p align="center">
  <img src="docs/rviz_drone.png" alt="RViz2 URDF Model" width="75%">
  <br>
  <em><b>RViz2 Visualization:</b> Modular Xacro/URDF model & TF coordinate frames</em>
</p>

---

## 🎯 Project Overview & Workflow
Developed as an academic robotics laboratory project, this repository demonstrates a complete **CAD-to-Simulation engineering pipeline**:
1. **3D Mechanical Modeling (Fusion 360):** Custom multi-component aircraft design including main fuselage (`base_link`), fixed wings (`main_wing`, `left_wing`, `right_wing`), tail assembly (`tail_boom`, `horizontal_stabilizer`, `vertical_stabilizer`), and four revolute rotor links.
2. **URDF/Xacro Generation:** Exported individual component meshes (`.stl`) and kinematic joint definitions into modular Xacro files (`drone_tarea.xacro`, `drone_tarea.gazebo`, `drone_tarea.trans`, `materials.xacro`).
3. **ROS 2 & Gazebo Integration:** Configured launch pipelines (`drone.launch.py`, `drone_gazebo.launch.py`, `drone_gazebo_control.launch.py`), Gazebo-ROS topic bridging (`ros_gz_bridge_gazebo.yaml`), joint controllers (`drone_control.yaml`), and a Python joint command publisher (`send_joints.py`).

---

## 🏗️ Repository Structure
```text
├── drone_tarea_description/        # Main ROS 2 package (ament_python)
│   ├── config/                     # RViz2 presets, Gazebo bridge & ros2_control configs
│   ├── drone_tarea_description/    # Python nodes (send_joints.py)
│   ├── launch/                     # Launch files for RViz2 & Gazebo simulation
│   ├── meshes/                     # 11 exported STL component meshes from Fusion 360
│   ├── urdf/                       # Modular Xacro, Gazebo plugins & transmission files
│   ├── package.xml                 # Package dependencies
│   └── setup.py                    # Entry points and build configuration
├── docs/                           # Media captures of Gazebo simulation
├── .gitignore
└── README.md
```

---

## 🛠️ Software Stack
* **CAD Design:** Autodesk Fusion 360
* **Framework:** ROS 2 (Humble / Jazzy)
* **Simulation & Visualization:** Gazebo Sim (`ros_gz_sim`, `ros_gz_bridge`), RViz2
* **Control & Description:** `xacro`, `robot_state_publisher`, `ros2_control`, Python 3 (`rclpy`)

---

## 🚀 Installation & Usage

### 1. Clone and Build
```bash
# Navigate to your ROS 2 workspace src folder
cd ~/ros2_ws/src
git clone https://github.com

# Build the package
cd ~/ros2_ws
colcon build --packages-select drone_tarea_description
source install/setup.bash
```

### 2. Launch Modes

#### Mode 1: RViz2 Model & Joint Visualization
Loads the Xacro robot description and opens RViz2 with `joint_state_publisher_gui`:
```bash
ros2 launch drone_tarea_description drone.launch.py
```

#### Mode 2: Gazebo Simulation with Joint Control
Spawns the drone inside Gazebo Sim, initializes the ROS-Gazebo bridge, and loads joint controllers:
```bash
ros2 launch drone_tarea_description drone_gazebo_control.launch.py
```

#### Mode 3: Send Joint Commands (Python Node)
```bash
ros2 run drone_tarea_description send_joints
```

---

## 🙏 Acknowledgments & Workflow Attribution
* **CAD-to-URDF Export Workflow & Plugin:** The export methodology from Autodesk Fusion 360 to ROS 2 / Gazebo Xacro format followed the tutorial and open-source plugin referenced below:
  * **Video Tutorial:** [Fusion to URDF ROS2 | Easy way using URDF Plugin (YouTube)](https://youtube.com)
  * **Exporter Plugin:** [fusion360-urdf-ros2 by runtimerobotics (GitHub)](https://github.com)
* **Author's Contributions:** Custom 3D modeling of the VTOL hybrid airframe in Fusion 360, joint/link hierarchy setup, ROS 2 workspace packaging, Gazebo bridge configuration, and Python joint control testing.
