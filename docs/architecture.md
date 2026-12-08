# 系统分工与实物接线

| 信号与方向 | 实现 |
| --- | --- |
| 双路 OV5640 → FPGA → RK3588 | FPGA 汇聚图像，板内以太网传输，板端 UDP 6102 接收。RK 侧处理双目画面、检测和跟踪。[推理代码](../Source/board/perception/) |
| MPU9250、三路超声波、四轮编码器 → FPGA | FPGA 完成采集、六轴姿态解算、实时避障、轮速 PI 和 PWM。原始惯性与编码器数据经 UDP 5016 发送，硬件姿态结果用 UDP 5017。[硬件说明](original/项目说明.txt) |
| USB 雷达 → RK3588 | 板端更新定位和地图，运行导航与目标任务。[RK 源码](../Source/rk/) |
| 手机 → RK3588 → FPGA | 手机提交请求，板端管理会话。手机自动避障由 FPGA 执行，确认新近障先撤销运动。命令看门狗为 500 ms。[版本记录](../VERSION.json) |
| RK3588 → HDMI / Android | 本机显示地图或双目遥测，手机通过视频服务查看图像。[手机界面](../Source/android/) |

## FMC 扩展板与线束

| 主控板位置 | 接口标注 |
| --- | --- |
| ![整车主控与扩展板](media/board.jpg) | ![FMC 转 GPIO、超声波及编码器与电机驱动线束特写](media/fpga-expansion.jpg) |

[双目与 IMU 接线](../Source/fpga/README.md) · [整车三视图](demo.md)
