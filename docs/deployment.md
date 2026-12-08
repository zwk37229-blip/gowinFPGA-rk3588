# 在 ACG138 上运行比赛版

部署使用原交付中的完整板端目录、位流和配套 APK。本地整理包保留在 `github-old/local-only/original/`。单独取得公开源码 ZIP 的读者需要另备这三项。校验值在[原始清单](../metadata/upstream-sha256.txt)。

| 设备 | 文件或目录 | 用法 |
| --- | --- | --- |
| FPGA | `FPGA/phone_robot_final_auto_nearstop.fs` | 用 Gowin Programmer 和本板原先验证过的下载配置烧录。器件为 GW5AT-LV60PG484AC1/I0。使用 Flash 时按板卡既有流程重新上电 |
| RK3588 | `acg138-final-auto-nearstop-20261104/` | 将整个目录拷至板端 `/root/` |
| Android | `Android/ACG138-Rover-v1.37.1-auto-fix.apk` | 在手机上安装配套 APK67 |

## Windows PowerShell 拷贝文件

从 `github-old` 打开 PowerShell。先在开发板本地终端用 `ip -4 addr show dev wlan0` 确认当前地址，并在旧版本自己的运行目录用 `sh begin stop` 停止旧会话。如果目标已存在，请先备份该目录。

```powershell
$BoardIP = Read-Host '输入板子当前的 wlan0 IPv4 地址'
$Runtime = (Resolve-Path '.\local-only\original\acg138-final-auto-nearstop-20261104').Path
scp -O -r "$Runtime" "root@${BoardIP}:/root/"
```

拷贝结束后，开发板应有 `/root/acg138-final-auto-nearstop-20261104/begin`。

## 开发板本地终端安装与启动

```sh
cd /root/acg138-final-auto-nearstop-20261104
sh fix-permissions.sh
sh verify.sh
sh begin drive
```

确认校验通过后启动。另一个板载终端可查看状态，结束时执行停车命令。

```sh
cd /root/acg138-final-auto-nearstop-20261104
sh begin status
sh begin stop
```

如果需要指定 USB 雷达设备和 HDMI 输出，可按[原部署说明](original/使用说明.txt)选择本车使用的设备。手机连入同一局域网，使用该车配置的配对码。原运行目录使用原版二进制，如果自行编译公开版，请在启动该板端服务前配置 `ROVER_PASSWORD`，手机上输入同一值。
