# macOS 桌宠开发与发布

以 Python + PySide6 Qt Widgets 为基线。在 Mac 的图形会话先验证源码入口、资源解码和所选部署版本，再增加 AppKit 桥接。Windows 上的分支模拟只能验证代码路由，共享测试与 macOS 原生验收分别记录。

## 窗口、鼠标与常驻

- 首次显示前设置 `WA_TranslucentBackground` 和 `FramelessWindowHint`；按订单测试 `WindowStaysOnTopHint`、前台焦点和透明边缘。普通置顶只作为当前桌面体验，勿据此承诺覆盖全屏应用。
- 默认可设为当前 Space。订单要求跨 Space 或全屏时，在 macOS 适配层评估 `NSWindow.collectionBehavior` 的 `canJoinAllSpaces`、`moveToActiveSpace` 与 `fullScreenAuxiliary`，按期望选择匹配策略，实测多个 Space、全屏 Spaces、退出全屏和焦点恢复。按订单区分同一应用的全屏、其他应用的全屏及 Stage Manager，记录实际可覆盖范围。
- 整窗穿透先试 `Qt.WindowTransparentForInput`，有必要时用 AppKit `NSWindow.ignoresMouseEvents`。验证独立菜单栏入口可以关闭穿透，并在 Safari 或 Finder 等另一进程验证点击传递。部分像素穿透单独评估与验证，透明绘制和 Qt 内部忽略事件均不能用作通过证据。
- 拖动沿用 Qt 全局逻辑坐标和系统阈值。位置用当前屏幕 `availableGeometry()` 与 Qt 屏幕变化信号维护。验证 Retina 与普通外屏混用、屏位交换、菜单栏和 Dock 方位、负坐标、拔屏与睡眠恢复。需要桥接 AppKit 时显式处理坐标原点及坐标单位。
- 常驻入口用 `QSystemTrayIcon` 作为菜单栏状态图标，测试菜单显示、隐藏、恢复、退出和空间不足时的可用性。Dock 可见版保持常规激活。仅菜单栏版用 `LSUIElement` 在 Bundle 中声明代理应用，发布前检查设置或输入窗口仍可激活，菜单栏不可用时有退出与恢复路径。源码直接运行与 Finder 启动 Bundle 分开测。

## 登录项与权限

- 登录启动默认关闭。macOS 13 及以上优先以已安装的 .app 测试 `SMAppService.mainApp` 的注册、取消和状态，核对系统设置中的登录项和用户批准状态。测试退出后重新登录、卸载或迁移位置、禁用后不自启以及单实例。旧版 macOS 只有在订单明确支持且可实测时才单列兼容实现。
- 普通窗口里的鼠标拖动和 UI 事件不应要求辅助功能权限。启用麦克风时写 `NSMicrophoneUsageDescription`，由用户主动触发系统提示，验证拒绝、撤回及离线降级。只有确有全局输入、辅助控制、屏幕读取或 Apple Events 场景才按实际 API 评估输入监控、辅助功能、屏幕录制及自动化权限。
- 需求方案交代采集、发送、保留和清除范围。权限缺失时保留桌宠基础动作，要求用户通过系统设置自主授权。签名 entitlement 按构建和功能最小范围配置。

## 芯片与目标系统

分别记录最低 macOS 版本、宿主芯片、Python 进程架构与 PySide6、Qt 插件、原生扩展等二进制所含切片。用 `sw_vers`、`uname -m`、Python 的 `platform.machine()`、`file` 或 `lipo -archs` 核对。Apple Silicon 原生用 `arm64`，Intel 用 `x86_64`。在 Apple Silicon 上使用 Rosetta 的结果单列，不能验证 Intel 实机。只有 Python 和依赖都满足相应架构时才选择 `universal2`，否则按订单拆成两种构建，或明确只支持一种架构。PyInstaller 按目标平台原生构建，支持范围以目标机结果为准。

## .app、DMG、签名和公证

1. 在目标 Mac 上用 PyInstaller 的 `--windowed --onedir` 或等效 spec 生成 .app，设置稳定的反向域名 `CFBundleIdentifier`、版本、应用图标及已选 Info.plist 用途说明。按目标选择 `--target-arch arm64`、`x86_64` 或 `universal2`。资源通过 spec 装入 Bundle，测试 Finder 和不同工作目录。Bundle 作为只读发布产物，用户数据写入应用数据目录。
2. 对外分发用订单授权的 **Developer ID Application** 证书，对嵌套可执行文件、框架、Qt 插件和外层应用正确签名并启用 Hardened Runtime 与安全时间戳。可用 PyInstaller 的 `--codesign-identity`，按实际需要提供 `--osx-entitlements-file`。用 `codesign --verify --deep --strict --verbose=2` 核验，检查签名身份、时间戳与 entitlement。完成 Bundle 内容后再签名。
3. 约定 DMG 时，使用 `hdiutil create` 或已验证的发布工具将已签名的 .app 做成磁盘映像，对发行 DMG 使用 Developer ID Application 签名。对最终 DMG 执行 `xcrun notarytool submit <文件> --keychain-profile <配置名> --wait`，记录提交 ID 与 Accepted 结果。用 `xcrun stapler staple <DMG>` 附票，再用 `xcrun stapler validate <DMG>` 验证。
4. 单独分发 .app 时，将签名的 .app 打成保留 Bundle 的 ZIP 提交公证。Accepted 后将票据附到原 .app 并验证，再重新创建用于交付的 ZIP。证书、密钥与 notarytool 凭据留在获授权的钥匙串或秘密存储。未取得发起公证的授权时，将发布状态记为待签名或待公证。
5. 对实际分发的文件保存 SHA-256、公证与签名日志。在干净目标 Mac 测试带隔离属性的下载件，用 Gatekeeper、Finder、从 DMG 拷贝到应用程序目录后的启动及离线票据复验。没有 Mac、目标架构、签名证书或验收证据时标“尚未验证 / 阻塞”，内部候选不标客户可交付。

参考 [Qt QWidget](https://doc.qt.io/qtforpython-6/PySide6/QtWidgets/QWidget.html)、[AppKit 窗口行为](https://developer.apple.com/documentation/appkit/nswindow/collectionbehavior-swift.struct)、[登录项](https://developer.apple.com/documentation/servicemanagement/smappservice)、[LSUIElement](https://developer.apple.com/documentation/bundleresources/information-property-list/lsuielement)、[PyInstaller macOS 构建选项](https://pyinstaller.org/en/stable/usage.html#macos-specific-options)、[Apple 分发与公证](https://developer.apple.com/documentation/xcode/packaging-mac-software-for-distribution)。
