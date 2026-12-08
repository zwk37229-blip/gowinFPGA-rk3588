# RK3588 导航与车载显示

板端接收 FPGA 的双摄画面及姿态，融合雷达与里程信息，维护地图并运行目标任务。手机自动避障请求可以单独交给 FPGA 的超声波控制逻辑。

| HDMI 双目与遥测 | HDMI 地图与任务状态 |
| --- | --- |
| ![车载显示屏上的双目画面与姿态](../../docs/media/hdmi-stereo.jpg) | ![车载显示屏上的地图](../../docs/media/hdmi-navigation.jpg) |

以上为比赛报告图 27 的两个界面。[参赛报告](../../docs/competition-report.pdf)

| 阅读方向 | 入口 |
| --- | --- |
| 定位与导航 | [定位](src/localization/) · [导航](src/navigation/) · [板载显示](src/ui/) |
| 摄像头与模型 | [推理程序](../board/perception/yolo11_pipeline.cpp) · [默认六类模型说明](../runtime/model/personnew-使用说明.txt) |
| 上板运行 | [启动脚本模板](../runtime/begin) · [完整运行目录的部署方法](../../docs/deployment.md) |
