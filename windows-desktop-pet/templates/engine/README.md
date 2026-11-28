# WishPet 桌宠核心运行模板

把本目录复制到已确认订单的 `project/`。在普通 Windows 会话中用 PowerShell 7 运行：

```powershell
python -m venv .venv
& ./.venv/Scripts/python.exe -m pip install -r requirements.txt
& ./.venv/Scripts/python.exe engine.py
```

该命令默认加载示例角色。左键短按播放一次开心表情，拖动时暂停动画，释放后回待机。右键退出，托盘可用且启用时也能隐藏、恢复和退出。

复制 `sample-role/` 到订单的 `assets/` 作为专属角色目录，更换同画布尺寸和锚点的透明 PNG，并编辑 `role.json`。若订单已有角色包，在同一个入口指定路径：

```powershell
& ./.venv/Scripts/python.exe engine.py --config './assets/角色包/role.json'
```

`window` 接受 `height`、`tray`、`topmost`，`animations` 中必须有循环待机 `idle`。每个动作的 `frames` 指向角色目录内 PNG，`duration_ms` 支持统一帧时长或逐帧时长，`loop` 控制循环。非循环动作播完返回待机。`events.click` 可指向任一已声明动作，删除该键可取消点击反馈。图片会在启动时校验和缓存，任何必需帧无效时显示带文件信息的错误。

## macOS 源码启动

在 Mac 的普通图形会话运行以下命令，先确认当前 Python 与所选系统和芯片兼容。

~~~sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python engine.py
~~~

同一个 engine.py 根据系统载入共用 core 与对应 platform 模块。macOS Dock 模式、Spaces、登录项、权限以及 APP / DMG、签名和公证见 [macOS 专项](../../references/macos-development.md)。模板的 Mac 分支仍需目标 Mac 实测，Windows 验证只覆盖 Windows 和跨平台分支选择。

window.click_through_control 默认关闭；启用且托盘或菜单栏入口可用时，可从该入口开启或恢复整窗鼠标穿透。已运行的透明、置顶、拖动、动画及右键路径继续复用。默认角色和 CLI 用法与原版兼容。参考 [跨平台架构](../../references/cross-platform-architecture.md)，按订单接入其他插件和发行配置。
