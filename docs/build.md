# 构建与本机回归

在仓库根目录使用 Python 3.9+。第二条命令还需要 PATH 中的 `javac` 和 `java`（推荐 JDK 17）。

```sh
python tools/verify.py
python tools/smoke.py
```

校验程序核对公开文件的 SHA-256 和展示页相对链接。回归程序用原项目的 AutoSwitch 类和语义服务实际的取消屏障方法，编译、运行两组 Java 用例，并核对手机与板端的令牌有效期以及请求顺序。

## 恢复构建输入

自行构建前，从本机交付的 `local-only/original` 或解压的 11 月 4 日 RAR 恢复 13 个原输入，包括 Gowin IP、RKNN 头文件、Wayland 库、Android 端 JNI、JAR 和语音模型。从公开仓库根目录执行以下命令，参数指向含 `Source` 和 `VERSION.json` 的原件根目录。

```powershell
python tools/restore_inputs.py '..\local-only\original'
```

| 组件 | 构建入口与工具 |
| --- | --- |
| FPGA | 在 Gowin 中打开 [phone_robot.gprj](../Source/fpga/phone_robot.gprj)，或用 Gowin 命令行运行 [build.tcl](../Source/fpga/build.tcl) |
| RK | [手机服务与显示、导航、目标程序的构建说明](../Source/docs/构建说明.txt)说明了 Zig 交叉编译环境、AArch64 系统头文件和各组件的入口 |
| Android | [build_apk.py](../Source/android_tools/build_apk.py) 使用 JDK、Android SDK、ECJ 与 D8。签名时使用自行保管的密钥 |
| 硬件回归 | [自动避障回归](../Source/tools/test_auto_merge.py)和[路线优化回归](../Source/tools/test_route_opt.py)需要相应的 HDL 仿真工具 |

公开版对三份文件做了配对设置调整，服务端要求配置密码，手机输入框留空。原始源码和签名 APK 保存在本地交付目录。[调整路径](../metadata/public-edits.txt) · [构建输入清单](../metadata/build-inputs.txt)
