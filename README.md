# ACG138 Rover · FPGA 与 RK3588 协同移动机器人

**2026-11-04 比赛版 · FPGA 超声波自动避障 · Android APK67**

小车从双目摄像头和激光雷达观察周围环境，手机可以看画面、手动驾驶、选择实物或发起导航。进入手机自动避障模式后，FPGA 直接处理三路超声波和四轮反馈。确认近障时，它先清零运动命令，再选择避让方向。

[实车演示](docs/demo.md) · [项目结构](docs/README.md) · [系统分工](docs/architecture.md) · [部署](docs/deployment.md) · [构建](docs/build.md) · [验证](docs/verification.md) · [English](docs/overview-en.md)

![ACG138 四轮实车，顶部为雷达，侧面为车载显示屏](docs/media/rover.jpg)

## 看小车运行

![比赛录像节选，展示车轮运动、导航与跟随](docs/media/field-demo.gif)

[完整解说视频，2 分 59 秒](docs/media/competition-demo.mp4) · [视频分段与硬件实拍](docs/demo.md) · [参赛技术报告，52 页](docs/competition-report.pdf)

| 手机上的双目检测 | 车载 HDMI 地图 |
| --- | --- |
| ![手机两路摄像头识别人和瓶子](docs/media/phone-detections.jpg) | ![车载 HDMI 屏幕显示地图和任务状态](docs/media/hdmi-navigation.jpg) |

## 本版的三条数据链

| 数据从哪里来 | 在哪里处理 | 去哪读代码 |
| --- | --- | --- |
| 双路 OV5640 图像 | FPGA 采集，RK3588 接收图像、运行六类 INT8 检测并跟踪目标 | [FPGA 工程](Source/fpga/) · [推理](Source/board/perception/yolo11_pipeline.cpp) · [目标跟踪](Source/objects/) |
| 手机自动驾驶请求 | 手机先完成停车与令牌事务。RK 把自动避障交给 FPGA，FPGA 依据测距与编码器反馈控制车轮 | [Android 入口](Source/android/) · [板端切换](Source/board/phone_auto_switch.h) · [避障状态机](Source/fpga/src/motion/robot_auto_stop.v) |
| IMU、里程及 USB 雷达 | FPGA 解算六轴姿态，RK 处理地图、导航与目标任务，手机和车载屏显示结果 | [IMU](Source/fpga/src/mpu9250/) · [RK 导航](Source/rk/) · [板端启动](Source/runtime/) |

版本记录注明 APK67 的自动模式入口曾在现场验证两次。比赛影像展示整车功能，本版的时序结果、现场记录及其适用范围见[验证说明](docs/verification.md)。

电脑上运行 `python tools/verify.py` 可检查文件与文档链接。安装 JDK 后，`python tools/smoke.py` 可重跑手机自动启动和取消屏障用例。[第三方材料与许可](LICENSES/README.md)
