<div align="center">

# 🐾 WishPet Studio

**许愿式桌宠定制工作室 —— 把你想要的角色，做成住在桌面上的小伙伴**

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![PySide6](https://img.shields.io/badge/UI-PySide6-41CD52?logo=qt&logoColor=white)](https://doc.qt.io/qtforpython-6/)
[![Windows](https://img.shields.io/badge/Windows-11-0078D6?logo=windows&logoColor=white)](#-平台支持)
[![macOS](https://img.shields.io/badge/macOS-支持-000000?logo=apple&logoColor=white)](#-平台支持)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

</div>

---

## ✨ 这是什么

WishPet Studio 是一套完整的**桌宠定制工作流**：客户提出「愿望」（文字、图片、照片或参考作品），工作室依次完成需求分析、角色设计、动画制作、跨平台开发、测试验收与打包交付，最终产出一只可以悬浮在桌面上、能互动会卖萌的专属桌宠。

- 🎨 **角色定制**：立绘、色板、表情与精灵图动画，全部按愿望量身设计
- 🖱️ **丰富互动**：点击、摸头、投喂、随机动作，还可选 AI 聊天与语音互动
- 📦 **开箱交付**：Windows 交付 EXE，macOS 交付 APP / DMG

## 🧩 可组合功能库

| 类别 | 可选模块 |
| --- | --- |
| **基础** | 桌面悬浮、透明窗口、置顶、鼠标拖动、系统托盘 |
| **动画** | 待机、行走、跳跃、睡觉、情绪变化 |
| **互动** | 鼠标点击、摸头、投喂、随机动作、语音互动 |
| **高级** | AI 聊天、长期记忆、语音识别、语音合成、学习提醒、番茄钟 |

窗口、动画、角色包与事件规则相互分离，每个模块都记录触发条件、依赖与验收项，按订单自由组合。

## 🔄 工作模式

| 模式 | 做什么 |
| --- | --- |
| **许愿接单** | 从愿望中提取角色特征、动画与交互，判断可行性，区分基础与高级功能，产出定制需求方案 |
| **角色视觉设计** | 定立绘、色板与辨识特征，再做表情、动画与精灵图，按母版统一检查 |
| **桌宠开发** | 复用跨平台核心，接入本单配置、资源与平台适配层 |
| **修改迭代** | 反馈定位到具体条目与素材版本，按确认范围修复并回归 |
| **交付验收** | 六组检查全部通过后按订单组包，交负责人确认发出 |

## 📁 仓库结构

```text
wishpet-studio/
├── README.md
├── LICENSE
└── windows-desktop-pet/
    ├── SKILL.md        # 工作室总纲：模式、规范与交付标准
    ├── agents/         # 各岗位的协作说明
    ├── examples/       # 从客户愿望到验收的实际调用示例
    ├── references/     # 角色设计、动画系统、跨平台架构等参考文档
    └── templates/      # 愿望记录、需求方案、验收清单等模板
```

## 🚀 快速开始

1. 从一份客户愿望开始，参考 [实际调用示例](windows-desktop-pet/examples/sample-customer-wish.md)；
2. 按 [SKILL.md](windows-desktop-pet/SKILL.md) 的工作模式推进：先出定制需求方案，确认范围后再进入设计与开发；
3. 交付前对照验收清单逐项检查，按平台打包发出。

## 💻 平台支持

| 平台 | 状态 | 交付形式 |
| --- | --- | --- |
| Windows 11 | ✅ 主要开发与实测平台 | EXE |
| macOS | 🚧 架构与流程已支持，实测未验证 | APP / DMG |

双平台共享 Python + PySide6 核心、资源与可移植插件，通过平台检测选用各自的适配层；两端按同一订单管理，但独立记录需求、构建与验收。

## 📄 许可证

本项目采用 [MIT License](LICENSE) 开源。
# task1
定制桌宠
适用于windows,mac(未验证)
