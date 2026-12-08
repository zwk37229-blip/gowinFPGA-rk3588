# 源码索引

读一次手机自动启动，可以从 [Android 自动切换](android/app/src/main/java/cn/acg138/rover/AutoSwitch.java) 追到 [RK 手机服务](board/phone_server.c)，再到 [FPGA 自动避障](fpga/src/motion/robot_auto_stop.v)。

| 子目录 | 内容 |
| --- | --- |
| [fpga/](fpga/) | 双目、超声波、姿态、轮速反馈、硬件避障与 Gowin 工程 |
| [board/](board/) · [objects/](objects/) | 视觉推理、手机与视频服务、目标关联和跟踪 |
| [rk/](rk/) · [sensor/](sensor/) | 板端定位导航、传感器接口与数据显示 |
| [android/](android/) · [android_tools/](android_tools/) | Android Java 与网页资源、构建及打包工具 |
| [runtime/](runtime/) · [policy/](policy/) | 运行脚本和配置模板、运动与定位策略 |
| [calibration/](calibration/) · [tests/](tests/) | 标定数据、自动事务、避障和路线优化测试 |
| [tools/](tools/) · [docs/](docs/) · [third_party/](third_party/) | 原项目构建工具、说明与依赖清单 |

[项目结构](../docs/README.md) · [在板上运行](../docs/deployment.md)
