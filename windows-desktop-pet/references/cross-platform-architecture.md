# Windows 与 macOS 跨平台架构

先锁定订单的发行平台、系统最低版本、芯片架构和启用模块。平台未指定时默认 Windows 11。双平台订单优先建立 Windows 版本和共享核心，再接入 macOS 并独立验收。明确只要 Mac 的订单直接走 macOS 路线。

## 目录与依赖方向

```text
project/
  engine.py                 # CLI、角色配置和 Qt 启动
  wishpet/
    core/                   # Qt 窗口、动画、鼠标输入和角色配置
    platform/
      windows.py            # Windows 窗口及托盘约定
      macos.py              # macOS 窗口及菜单栏约定
  assets/                   # 渲染、音频与动画的共用素材
  plugins/                  # 本单启用的场景功能
```

模板的入口 **`python engine.py --config 路径`** 保持兼容。旧示例仍在 `sample-role/`，新订单把自己的包放在 `assets/`。源码中的平台模块放在 `wishpet.platform` 命名空间内，避免遮蔽 Python 标准库的 `platform`。

- 入口根据 `sys.platform` 选择 `win32` 或 `darwin` 适配，其他系统给出明确提示。只有选中的平台适配需要被初始化。芯片评估另外检查 Python 进程、宿主、二进制和依赖架构。平台选择和芯片覆盖在验收记录中分开。
- 核心维护逻辑坐标、拖动阈值、角色包、帧缓存、动画状态和 Qt 菜单。平台层提供窗口标志和状态入口，向原生 API 传递能力时仅在对应系统内导入其依赖。
- 交互插件用输入信号和受控操作访问核心，例如开始动画、安排提醒、取消网络请求。插件随订单配置启用，按平台能力降级。macOS 的可选 PyObjC 等原生依赖放在 Mac 构建依赖中，Windows 保持自己的依赖与打包方式。
- 未选中的客户数据不进入包。每份订单保留独立角色、配置、批准素材、构建目录和运行数据命名空间。运行数据用 Qt `QStandardPaths` 的应用数据位置，按订单和应用标识隔离。公共修复按版本回归两个角色包，再在目标平台各做一次验收。

## 平台行为映射

| 能力 | Windows | macOS |
| --- | --- | --- |
| 透明、置顶 | 沿用 frameless、translucent、Tool 和可配置 topmost | Qt 透明无边框、可配置普通窗口置顶。Dock、Space 和全屏按 Mac 专项规则 |
| 拖动、显示器 | Qt 逻辑坐标、原有拖动阈值和工作区恢复。检查混合 DPI | 同一拖动路径，检查 Retina 与外屏、菜单栏和 Dock 工作区、睡眠和拔屏 |
| 鼠标穿透 | 整窗走 Qt 标志，可选透明像素命中按原 Windows 规范 | 整窗以 Qt 标志为初始实现。需要时在 Mac 适配层接入 AppKit，并验证底层应用实际收到点击 |
| 常驻入口 | Qt 系统托盘与窗口右键菜单 | Qt 菜单栏状态图标与窗口右键菜单。Dock 或菜单栏模式按订单确认 |
| 开机启动 | 按需启用当前用户的启动快捷方式，测试退出、重登和禁用 | macOS 13 起优先试 `SMAppService.mainApp`，安装包与登录后复验 |
| 发行 | Windows 原生构建 EXE | macOS 原生构建 .app，按约定分发 APP 或 DMG |

模板可验证 Qt 层的透明、置顶、拖动、状态图标和可选整窗穿透；菜单栏代理模式、原生 Space 策略、登录项和签名脚本属于订单适配点。按 [macOS 专项](macos-development.md) 实机验证后再承诺支持。
