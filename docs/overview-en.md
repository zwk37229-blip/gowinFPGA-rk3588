# ACG138 Rover · Competition snapshot

This November 4, 2026 release pairs a Gowin GW5AT-60B FPGA with an RK3588 and an Android controller. The FPGA captures stereo video, processes the IMU, reads three ultrasonic sensors and controls four wheels. In phone-initiated automatic obstacle avoidance, it clears the motion command when a new near obstacle is confirmed, then chooses an avoidance direction.

![Four-wheel rover with stereo cameras, lidar and onboard display](media/rover.jpg)

The RK3588 handles detection, tracking, mapping and navigation. The default INT8 detector has six classes, including person, bottle and box. Android version code 67 aligns the automatic-start token lifetime with the server. The archived field logs confirm two entries into automatic mode. Full vehicle performance was not retested for this patch.

[Watch the narrated demo](media/competition-demo.mp4) · [Browse the code](../Source/README.md) · [Verification scope](verification.md) · [中文首页](../README.md)
