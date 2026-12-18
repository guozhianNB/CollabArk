# 仿真

存放车辆模型、比赛场地、仿真启动配置及仿真专用工具。

- `Gazebo_sim/`：现有主车模型、场地资源及模型验证工具。
- `collabark_sim/`：ROS 2 仿真集成包，包含启动文件、桥接配置和场景。

实车平台代码分别放在根目录对应的平台文件夹。

## 选择入口

主车底盘、相机、IMU 的独立验证从 [main_vehicle](Gazebo_sim/Models/main_vehicle/README.md) 进入；ROS 2 集成场景使用 collabark_sim。两套场景分别维护自己的模型和桥接配置，当前不会自动同步，话题也不同。Gazebo_sim/world_model/ 为单独保留的场地资源。

### 主车独立验证

从仓库根目录的 PowerShell 执行：

```powershell
& ./sim/Gazebo_sim/Models/main_vehicle/启动仿真.ps1
```

脚本使用 WSL 的 Ubuntu-24.04 发行版，需要预装 Gazebo Harmonic。遥控、传感器和验证方法见模型 README；ROS 2 接入见 [小车对接说明](Gazebo_sim/小车对接说明.md)。

### ROS 2 集成场景

安装 ROS 2 Jazzy、Gazebo Harmonic、ros_gz、colcon 和 RViz2 后，在 Ubuntu / WSL 终端从仓库根目录执行：

```bash
source /opt/ros/jazzy/setup.bash
colcon build --base-paths sim/collabark_sim
source install/setup.bash
ros2 launch collabark_sim sim.launch.py
```

无图形界面运行时，在最后一条命令后添加 `gui:=false rviz:=false`。集成包现有话题为 /leader/...；独立主车 ROS 桥接使用 /cmd_vel 等话题。这里只记录现有行为，团队共同接口尚未确定。

## 模型与验证记录

独立模型生成入口为 main_vehicle/tools/build_model.py，输出至 main_vehicle/models/main_vehicle/，也是 run.sh 实际加载的位置。根层的 model.sdf、model.config 为现有副本，修改参数时不要在两处独立编辑。集成场景加载 collabark_sim/models/ 下的资源。

模型、贴图、第三方许可证和来源版本随 Git 提交。verification/ 中现有 JSON 为历史验证记录，不代表当前环境已重新验证；日志和缓存由忽略规则排除。
