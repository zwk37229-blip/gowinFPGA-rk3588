# Android 手机控制台 · APK67

控制台并排显示左右摄像头的检测结果，右侧保留姿态、三路距离与手动遥控。进入地图页后，可以查看车身位置、路线和导航状态。

![手机上的双目检测、姿态与方向盘](../../docs/media/phone-detections.jpg)

![手机栅格地图与目标导航界面](../../docs/media/phone-map.jpg)

本包保留 Android 应用 Java 源码和网页资源。配套 APK 文件名为 `ACG138-Rover-v1.37.1-auto-fix.apk`，Gradle 记录的版本名为 `1.37.1-color-size`，版本号为 67。

自动模式启动时先等待语音任务取消，再停车、请求准备令牌并提交启动。手机与 RK 都按 8 秒校验令牌有效期，手机操作预算仍为 2500 毫秒。[自动切换](app/src/main/java/cn/acg138/rover/AutoSwitch.java) · [Activity](app/src/main/java/cn/acg138/rover/MainActivity.java) · [控制台](app/src/main/assets/index.html) · [原始修复记录](../../docs/original/自动模式修复说明.txt)
