# 智能主车初版：四轮麦轮 / 车头相机 / IMU

面向本机 Ubuntu-24.04 WSL、ROS 2 Jazzy、Gazebo Harmonic 8.15。无须编译、无须联网下载模型。不包含机械臂和末端摄像头。

## 启动

以下各终端命令均从仓库根目录开始执行。

Windows PowerShell 中执行：

```powershell
& ./sim/Gazebo_sim/Models/main_vehicle/启动仿真.ps1
```

也可以在 Ubuntu 终端执行：

```bash
cd sim/Gazebo_sim/Models/main_vehicle
bash run.sh
```

另开一个 Ubuntu 终端控制：

```bash
cd sim/Gazebo_sim/Models/main_vehicle
python3 tools/teleop.py
```

W/S 前后，A/D 左右横移，Q/E 原地转向，空格停止，X 退出。需要保持键盘终端焦点；键盘指令停止重复后约 0.3 秒发送零速度。直接使用 Gazebo 话题发速度时，应自行发送停止指令，驱动插件不保证命令超时停车。

## 模型参数

| 项目 | 参数 |
|---|---|
| 坐标 | +X 车头，+Y 左侧，+Z 向上；单位 m、kg、rad |
| 非机械臂整车平面外廓 | 260×260 mm，含轮胎、电机占位与车头相机壳体/镜头 |
| 底盘主体 | 260×185 mm |
| 轮直径 / 宽度 | 80 / 35 mm |
| 轴距 / 左右轮中心距 | 180 / 225 mm |
| 总质量 | 2.735 kg；用于早期仿真的估值 |
| 底板最低点离地 | 约 47 mm |
| 相机光心 | (130, 0, 128) mm；朝 +X |
| 相机 | RGB，640×480，30 Hz，水平视场角 80° |
| IMU 原点 | (0, 0, 115) mm，轴向与车体一致 |
| IMU | 200 Hz；角速度白噪声标准差 0.002 rad/s；加速度 0.02 m/s² |

IMU 线加速度包含静止时约 +9.8 m/s² 的竖直比力；姿态采用 Gazebo IMU 的仿真参考输出，不等价于真实惯导融合算法。当前未配置温漂、随机游走或固定偏置。电机仅以刚性几何和整车估算惯量表示，没有电气模型。

麦轮采用 Linorobot2/Gazebo 官方示例同类的各向异性摩擦近似：圆柱接触、四轮不同的 45° 摩擦方向。外观上的滚子为随轮运动的装饰几何，没有独立被动关节。适合当前平地运动需求。质量、摩擦、噪声仍需依据真实硬件校准。

## 文件与话题

- `models/main_vehicle/model.sdf`：可单独使用的模型；`model.config` 为模型索引。
- `worlds/demo.sdf`：地面、网格、橙色视觉目标和车辆。
- `tools/build_model.py`：集中修改尺寸、外形、质量与传感器参数，然后重新生成 SDF。
- `tools/verify_sim.py`：隔离 Gazebo 通信分区的实际加载、运动、IMU、相机验证；不会操作日常仿真实例。
- `third_party/linorobot2`：固定版本的上游参考配置、许可证和提交号。

| Gazebo 话题 | 消息 |
|---|---|
| `/main_vehicle/cmd_vel` | gz.msgs.Twist |
| `/main_vehicle/odom` | gz.msgs.Odometry，轮速运动学里程计 |
| `/main_vehicle/imu` | gz.msgs.IMU |
| `/main_vehicle/front_camera/image` | gz.msgs.Image |
| `/main_vehicle/joint_states` | gz.msgs.Model |
| `/main_vehicle/tf` | gz.msgs.Pose_V |
| `/model/main_vehicle/pose` | gz.msgs.Pose_V，仿真真值 |

在 Gazebo GUI 的 Image Display 插件中选择图像话题即可看前视图。

在其他世界中使用时，将本目录 `models` 加到 `GZ_SIM_RESOURCE_PATH`，include `model://main_vehicle`；世界需要 Physics、Imu 和 Sensors 系统，Sensors 使用 ogre2。启动时给车辆 Z 方向约 3 mm 的落地余量。

## 可选 ROS 2 桥接

另开终端，从仓库根目录执行。

```bash
source /opt/ros/jazzy/setup.bash
cd sim/Gazebo_sim/Models/main_vehicle
ros2 run ros_gz_bridge parameter_bridge --ros-args -p config_file:=$PWD/config/bridge.yaml
```

配置映射到 `/cmd_vel`、`/odom`、`/imu/data`、`/front_camera/image_raw`、`/clock`。算法节点应启用 use_sim_time。此配置不构建完整 ROS TF 树，也不启动 robot_state_publisher、定位、导航；本次实测通过的是 Gazebo 原生接口，ROS 桥接命令单独作为接入入口提供。

## 验证与来源

```bash
python3 tools/build_model.py
python3 tools/check_geometry.py
gz sdf -k models/main_vehicle/model.sdf
python3 tools/verify_sim.py
```

实测结果和服务日志保存在 `verification/`。验证检查真值位移而非仅检查轮速里程计，覆盖静止漂移、前进、左横移、逆时针转向、图像分辨率和 IMU 重力响应。

底盘关节命名、麦轮摩擦方向与 MecanumDrive 配置参考并改编自 Linorobot2 Jazzy：
https://github.com/linorobot/linorobot2/tree/jazzy

固定提交见 `third_party/linorobot2/REVISION.txt`。原始参考文件及 Apache-2.0 许可证已随附。生成器与车辆几何为本项目定制；当前未直接加载上游 ROS 工程，也不需要安装 Linorobot2。上游默认模型的尺寸、质量和惯量均已修改。

2026-12-17 范围更新：先只做麦轮底盘、车头相机和 IMU；原调研记录中的机械臂组合是后续候选，本版未引入。
