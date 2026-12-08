# FPGA 采集与近障停车

Gowin 工程的顶层为 `camera_dual`，目标器件为 GW5AT-LV60PG484AC1/I0。双目相机接 P7，IMU 接 P10。实际信号分配以工程约束为准。

![双目 OV5640 与 MPU9250 实拍，图中标有 P7 和 P10](../../docs/media/stereo-wiring.jpg)

| 从哪个接口读起 | 工程位置 |
| --- | --- |
| 双摄、以太网与引脚 | [顶层](src/vendor/camera_dual.v) · [引脚](src/vendor/camera_dual.cst) · [时序约束](src/vendor/camera_dual.sdc) |
| IMU、三路超声波 | [MPU9250](src/mpu9250/) · [测距接收](src/ultrasonic/) |
| 确认近障、撤销驱动、选择方向 | [自动状态机](src/motion/robot_auto_stop.v) · [自动测距](src/motion/robot_auto_sonar.v) |
| 编码器反馈、PI 与电机输出 | [四轮控制](src/motion/robot_motion.v) · [反馈保护](src/motion/robot_feedback_guard.v) |

[打开 Gowin 工程](phone_robot.gprj) · [构建脚本](build.tcl) · [恢复厂商 IP](../../docs/build.md) · [FMC 线束实拍](../../docs/architecture.md)
