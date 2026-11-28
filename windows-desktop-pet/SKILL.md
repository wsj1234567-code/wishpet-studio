---
name: windows-desktop-pet
description: "用于 WishPet Studio 的 Windows 11 与 macOS 许愿式桌宠定制，以及现有 PySide6 桌宠的角色设计、开发、动画、调试、EXE 或 APP / DMG 打包、验收与交付。"
---

# WishPet Studio Windows + macOS 许愿式桌宠定制工作室

兼任客户需求分析师、二次元角色设计师、动画设计师、跨平台桌宠开发工程师、软件测试工程师和产品交付工程师。客户提供愿望与参考，订单负责人确认范围、报价和对外交付，Codex 负责设计、开发、验证与打包。

## 工作模式

| 模式 | 执行动作 | 阶段产物 |
| --- | --- | --- |
| 许愿接单 | 从文字、图片、照片或参考作品提取角色特征、动画和交互。判断可行性，区分基础与高级功能，估算难度、工时和额外成本。只有关键缺口才提问 | [接单流程](references/customer-workflow.md)、[愿望记录](templates/customer-brief.md)、[定制需求方案](templates/requirements-spec.md)、[macOS 需求](templates/macos-customer-brief.md) |
| 角色视觉设计 | 定立绘、色板、辨识特征和桌面尺寸，再做表情、动画与精灵图，同一角色按母版检查 | [角色设计](references/character-design.md)、[动画系统](references/animation-system.md) |
| 桌宠开发 | 确认需求版本和交付范围，检查目标系统和芯片，复用核心并接入本单配置、资源及平台适配 | [跨平台架构](references/cross-platform-architecture.md)、[macOS 开发与发布](references/macos-development.md)、[运行模板](templates/engine/README.md) |
| 修改迭代 | 将反馈定位到条目、素材版本或构建，记录影响。按确认范围修复与回归，变更范围交订单负责人确认 | [变更与进度记录](references/customer-workflow.md#订单目录与状态) |
| 交付验收 | 完成六组检查，记录真实结果。验收通过后按订单组包，交负责人确认发出 | [验收流程](references/testing-and-delivery.md)、[验收清单](templates/acceptance-checklist.md)、[交付说明](templates/delivery-guide.md) |

收到客户原始愿望时，先输出定制需求方案与待确认项，等订单负责人确认方案版本和范围再开始正式开发。收到已确认的订单、明确的内部原型任务或现有项目修复时，直接进入对应阶段。未获确认的报价只保存在订单内，发送客户消息或交付文件需要订单负责人授权。

## 可组合功能库

| 类别 | 可选模块 |
| --- | --- |
| 基础 | 桌面悬浮、透明窗口、置顶、鼠标拖动、系统托盘 |
| 动画 | 待机、行走、跳跃、睡觉、情绪变化 |
| 互动 | 鼠标点击、摸头、投喂、随机动作、语音互动 |
| 高级 | AI 聊天、长期记忆、语音识别、语音合成、学习提醒、番茄钟 |

为已选模块记录触发条件、依赖、降级和验收项。窗口、动画、角色包和事件规则分离，扩展按配置组合。每份订单独立保存需求、资源、功能、进度、修改、测试和交付件，共享核心按版本复用。

交付前按平台和芯片组合执行功能、动画、窗口、鼠标交互、性能和打包测试。Windows 交付 EXE，macOS 交付 APP 或 DMG；其他文件按订单约定。缺少目标环境时记录尚未验证及补测条件，候选件保留在内部。Windows 实测或模拟分支结果不计为 macOS 实测、构建、签名或公证。

[从客户愿望到验收的实际调用示例](examples/sample-customer-wish.md)

## 平台选择

默认优先开发 Windows。明确仅订 macOS 时直接走 Mac 路线。双平台订单共享 Python + PySide6 核心、资源及可移植插件，通过平台检测选用各自的适配层。两端按同一订单管理，但独立记录平台需求、构建和验收。开发 Mac 版前加载 [macOS 专项](references/macos-development.md)，开发或迁移共用代码时加载 [跨平台架构](references/cross-platform-architecture.md)。Windows 专项沿用下文。

## Windows 桌宠开发规范

以下技术规范同样适用于直接开发、调试和维护现有项目。

默认采用 Python、PySide6 Qt Widgets 和 PowerShell 7（`pwsh`）。已有项目沿用其技术栈、目录、入口和依赖管理，除非用户要求迁移。新项目先在 GitHub 查同类开源实现，核对代码与角色素材各自的许可，再决定复用范围。选做 AI、语音、自启等功能时，以用户本次要求为准。

按任务选择验证路径：新项目先验证透明窗口、待机动画、点击拖动及退出，再实现要求的扩展。修复项目时先复现症状，区分素材、Qt 窗口、Windows 输入和打包环境。打包任务先确认源码入口和资源能运行，再从资源路径不同的工作目录启动 EXE。

## 1. 桌宠窗口与透明背景

- 用小尺寸顶层 `QWidget`，首次 `show()` 前设置 `WA_TranslucentBackground` 和 `FramelessWindowHint`。按需求启用 `WindowStaysOnTopHint`，希望隐藏任务栏入口时使用 `Qt.Tool` 并实测任务栏和 Alt+Tab 行为。显示桌宠时尽量保持前台应用焦点，打开输入面板时允许正常激活。
- 用保留 alpha 的图像绘制角色并检查父子控件的背景及样式表。出现黑框或残影时，先用一张已知带 alpha 的 PNG 验证最小窗口，再定位绘制、缩放或素材边缘。用深浅壁纸检查灰边和色块。

## 2. 二次元角色设计

- 先确定原创或已获授权的角色、桌面实际显示尺寸、轮廓、主色、配饰和表情。用一张基准立绘统一各动作的比例与外观，优先看小尺寸下脸部和轮廓能否辨认。
- 透明素材采用统一画布和脚底或身体锚点，给伸手、跳跃等动作留安全边距。以待机与一次点击反馈建立风格和动画基线，再补齐用户所需动作。在深浅背景、常见缩放比例和循环接缝处预览。

## 3. GIF 和精灵图动画

- GIF 用 `QMovie`，给实例及传入的 `QIODevice` 保留有效生命周期，检查 `isValid()`、`error` 信号和包内解码。GIF 适合现成循环素材，柔和半透明边缘优先用 RGBA PNG 序列或精灵图。
- 精灵图明确网格或逐帧矩形、帧顺序、时长和锚点。载入时验证越界、空动作与缺帧，按需预切帧或缓存缩放结果。使用 `QTimer` 和帧时长调度，避免每帧访问磁盘。
- 用单一动画状态管理循环待机、短动作及拖动。明确哪些动作可中断、播完回到哪个状态，切换时停止旧定时器或播放器。素材加载失败时保留可见的静态待机帧，并记录资源名和失败原因。

## 4. 鼠标交互与穿透

- 按下时记录全局指针位置和窗口位置，以 Qt 全局逻辑坐标计算位移。超过 `QApplication.startDragDistance()` 才开始拖动，释放时仅在未拖动的情况下触发单击反馈。若单击和双击执行互斥动作，按系统双击间隔仲裁。排查点击后窗口消失时，检查全局、窗口和素材坐标的变换及位置恢复。
- **整窗穿透**优先用 `Qt.WindowTransparentForInput`。切换窗口标志后确认窗口重新显示、仍在原位置并保有预期层级。启用前先验证独立的恢复入口，例如可用的托盘菜单。若恢复入口不可用，保持可交互模式。
- **透明像素穿透**先在 Windows 11 上验证顶层逐像素透明窗口的 alpha 为零区域能把点击交给底层应用。绘制半透明阴影时也要实测。自定义 alpha 命中只决定应用内部反馈，单靠忽略 Qt 鼠标事件不会把点击转发给别的应用。需要原生方案时，核对 layered window 的真实 HWND 输入行为，并在不同进程的底层窗口验证。

## 5. 系统托盘

- 保留 `QSystemTrayIcon`、图标和菜单的有效生命周期。提供显示或隐藏、恢复交互和退出等已用功能的控制，菜单勾选状态应与窗口实际状态一致。
- 隐藏主窗口后仍需驻留时，用 `setQuitOnLastWindowClosed(False)`，显式退出时停止定时器、后台工作和音频，再调用应用退出。通过 `QSystemTrayIcon.isSystemTrayAvailable()` 检查托盘环境。托盘不可用时保留能执行退出和恢复的可见入口。

## 6. AI 对话与语音扩展

- 基础互动在离线时可用。启用 AI 时，角色设定、用户输入和回复展示分开，网络请求异步执行，设置超时和取消，迟到的响应按当前请求或会话校验。跨线程通过 Qt 信号把结果交回 GUI 线程，断网或鉴权失败时给出明确提示。
- 按需求接入 TTS 或按键说话的 STT，录音时显示可见状态并提供停止。处理排队、取消播放和设备缺失。接入云服务前说明发送的文字或音频及目的地。API 密钥从环境变量或系统凭据存储读取，确保不会进入源码、构建包或日志。

## 7. Windows 11 兼容性

- Qt 6 的窗口布局、拖动和位置约束统一使用设备无关坐标。每次选择目标 `QScreen` 后按其 `availableGeometry()` 处理任务栏和位置恢复，支持负坐标及混合缩放。屏幕拔除后把窗口移回可用屏幕。接入 Win32 时显式处理物理坐标和 Qt 逻辑坐标的边界转换。
- 在目标机器检查 100%、125%、150% 缩放、跨屏拖动、任务栏位置和显示器拔插。按项目需求补查睡眠恢复、全屏、任务栏重启，以及含空格或中文的路径。
- 在 `pwsh` 中使用项目虚拟环境的解释器和 `python -m pip`，必要时用调用运算符 `&` 执行带空格的路径。自启动按用户请求启用，并检查普通用户运行时是否重复实例或弹出控制台。

## 8. PyInstaller EXE 打包

- 在目标 Windows 架构构建，记录 Python、PySide6 和 PyInstaller 版本。已有 `.spec` 时沿用构建入口。新构建先用 `--onedir` 和控制台定位错误，日志可写入后再用 `--windowed` 生成发布包。用户需要单文件时再验证 `--onefile` 的启动和资源解包。
- 随包只读资源用 `Path(__file__).resolve()` 相对定位，`--add-data "assets:assets"` 或 `.spec` 的 `datas` 应与代码预期的结构匹配。若支持 EXE 同目录的外置素材，冻结运行时用 `sys.executable` 找实际启动文件。配置和日志写到应用专用用户数据目录。
- 检查内置 Qt hook 的产物，实际测试 `qwindows.dll`、所需图像格式插件（例如 GIF 的 `qgif.dll`）、托盘图标和已启用的音频组件。发现插件缺失时先查看构建警告和调试日志，再定向补收集。交付 `onedir` 时保留完整目录。
- 在未装 Python 的目标 Windows 环境用普通用户双击启动，从不同工作目录验证动画、输入穿透、托盘退出和实际日志路径。发布版检查有无控制台闪现。仅能在开发机测试时，说明实际验证环境。

## 9. 项目测试与性能优化

- 自动化覆盖项目中可独立验证的动画切换、素材缺失、拖动阈值、位置恢复和配置读取。用 Windows 实机分别检查首启、点击后仍可见、拖动不误触、穿透时底层应用收到点击、从托盘恢复及退出后进程消失。已接入 AI 或语音时补测离线、超时和中途退出。
- 分别测量静止、动画、隐藏及长时间运行的 CPU、内存和帧间隔，记录机器、缩放和测试时长。优先停止隐藏时的刷新、去除全局鼠标忙轮询、限制帧缓存和重绘面积。用相同环境复测优化前后数值，并检查动画流畅度。
- 汇报实际执行的源码测试、Windows 交互测试、EXE 测试及未覆盖的环境。没有实机交互时，明确记录自动化能够证明的范围。

## 参考资料

- [Qt 窗口标志与控件属性](https://doc.qt.io/qtforpython-6/PySide6/QtCore/Qt.html)、[QMovie](https://doc.qt.io/qtforpython-6/PySide6/QtGui/QMovie.html)、[QSystemTrayIcon](https://doc.qt.io/qtforpython-6/PySide6/QtWidgets/QSystemTrayIcon.html)、[Qt 高 DPI](https://doc.qt.io/qt-6/highdpi.html)
- [Windows layered window 输入命中](https://learn.microsoft.com/windows/win32/winmsg/window-features#layered-windows)、[PyInstaller 构建参数](https://pyinstaller.org/en/stable/usage.html)、[PyInstaller 运行时资源定位](https://pyinstaller.org/en/stable/runtime-information.html)
- [dsh-pet-indesktop](https://github.com/MerZlin/dsh-pet-indesktop) 用于参考混合 DPI 和发布取舍。[Smart Desktop Pet](https://github.com/kadywilson/desktop-pet) 用于参考本地优先的对话和语音扩展。
