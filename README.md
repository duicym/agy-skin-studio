<div align="center">
  <img src="./assets/logo.svg" width="88" height="88" alt="Antigravity Skin Studio logo" />
  <h1>Antigravity Skin Studio · 反重力换肤工坊</h1>
  <p>为 <strong>Google Antigravity</strong> 打造透明毛玻璃主题、全身壁纸、<strong>16 帧真逐帧动画输入框伴侣</strong>、<strong>7 档实时限额虚弱曲线</strong>与<strong>断点截断流光边框</strong>的可复用 Skill &amp; 预设仓库。</p>
</div>

---

## 效果预览（内置预设：`jinx-shimmer`）

### 实装界面效果图

| Home 首页（待机静止等待 · 92% 紫晶流光环） | Chat 对话页（执行中 16 帧动画 + 涂鸦 · 68% 断点截断流光） |
| :---: | :---: |
| ![Home UI Showcase](./assets/demo-home.png) | ![Chat UI Showcase](./assets/demo-chat.png) |

> 注：以上两张效果图直接由仓库内的真实预设资源（`bg-home.webp`、`bg-chat.webp`、`jinx-shimmer.json` 与 `powertools-custom.css`）在无头 Chrome 中按 `1440×900` 实时渲染生成。

### 原始全身壁纸

| 首页全身星空极光壁纸（Home） | 聊天页左侧全身 + 右侧暗紫留白（Chat） |
| :---: | :---: |
| ![Jinx Home Wallpaper](./presets/jinx-shimmer/theme/assets/bg-home.webp) | ![Jinx Chat Wallpaper](./presets/jinx-shimmer/theme/assets/bg-chat.webp) |

### 输入框右上角：16 帧 2× Retina 真逐帧动画（靴底重心对齐，零假晃动）

![Jinx 16-frame sprite preview](./assets/preview-jinx-16frames.png)

- **0–3 帧**：砰砰机枪扫射（枪口火光、抛壳、大笑甩辫、冒烟眨眼）
- **4–7 帧**：嚼火者手雷抛接（下蹲、腾空抛雷、旋转、稳稳接住）
- **8–11 帧**：鱼骨头火箭炮（扛炮、张口蓄能、喷火后仰、紫烟圈大笑）
- **12–13 帧**：微疲托腮眨眼打哈欠（`warning` 20%–49%）
- **14–15 帧**：残血落泪发抖（`critical` 1%–19% &amp; `0%` 灰暗耗尽）

## 核心亮点

- **双层架构，零侵入**：
  - **Layer 1 — 原生 Antigravity 主题插件**：核心透明深紫毛玻璃配色（WCAG AA 全达标）、全身 `home`（`0.92`）/ `chat`（`0.54`）`.webp` 壁纸。
  - **Layer 2 — Agy Powertools Custom CSS**（184.1 KiB / 上限 256 KiB，热更新 ~4 秒生效）：`backdrop-filter` 真毛玻璃、16 帧单图集逐帧动画、6 帧纯《双城之战》霓虹涂鸦（`base64` 编码防 `#` 截断）、零篡改 Powertools 本体或 `settings.json`。
- **7 档实时限额渐进虚弱**：直接联动 `composerQuotaHalo` 的 `data-tone` / `data-percent`（`80–100%` / `50–79%` / `35–49%` / `20–34%` / `10–19%` / `1–9%` / `0%`）。
- **未执行时静止等待，执行中才开启动画与涂鸦**：待机画面清爽不打扰；发送消息瞬间唤醒 **100 拍不规则伪随机真动作（~9.8 FPS）** + 涂鸦飘出。
- **流光严格只沿剩余有效边框流动**：直接驱动 SVG `<linearGradient>` `<stop>` 错峰渐变，**断掉/已用完的区域绝不透光**。
- **无障碍兼容**：完整支持 `prefers-reduced-motion: reduce`。

## 环境依赖

- **仅换主题和壁纸**：原生 Antigravity 即可（无任何额外依赖）。
- **动态伴侣 + 实时限额虚弱 + 流光边框 + 毛玻璃**：需安装并启用 **Agy Powertools**，并开启 **Custom CSS**（默认目标 `pixel-mascots`）与 **Composer Quota Halo**。
- **自己打包新皮肤**：Python 3 + `Pillow`（校验与安装脚本仅依赖 Python 标准库）。

## 快速开始

### 方式一：一键安装内置 `jinx-shimmer` 预设

```bash
git clone https://github.com/duicym/agy-skin-studio.git
cd agy-skin-studio

# 先演练查看目标路径
python3 skills/agy-skin-studio/scripts/install_preset.py presets/jinx-shimmer --dry-run

# 正式安装（自动备份你原本的 pixel-mascots.css）
python3 skills/agy-skin-studio/scripts/install_preset.py presets/jinx-shimmer
```

安装完成后：
1. 在 Antigravity 打开 `customization://jinx-shimmer-theme`（或在 **Settings > Appearance > Preset**）点击 **Apply** 应用 **紫晶金克丝 · 透明暗紫**。
2. 确保 **Agy Powertools** 中已开启 **Custom CSS**（选择 `pixel-mascots`）与 **Composer Quota Halo**，约 4 秒热更新生效。

### 方式二：安装为 Antigravity Skill，定制你自己的角色皮肤

将本仓库复制到你的全局技能目录或插件目录：

```bash
# 作为全局 Skill 安装
mkdir -p ~/.agents/skills
cp -R skills/agy-skin-studio ~/.agents/skills/agy-skin-studio

# 或作为完整 Plugin 安装
cp -R . ~/.gemini/config/plugins/agy-skin-studio
```

然后直接对 Antigravity 说：
- *「帮我一键安装 Jinx Shimmer 紫晶金克丝换肤预设」*
- *「用 `agy-skin-studio` 帮我定制一套赛博蓝透明主题 + 右上角动效角色」*
- *「校验我的 Antigravity 主题插件和 Powertools Custom CSS」*

### 方式三：手动调用构建 / 校验脚本

```bash
# 由 4 张 1536x1024 素材构建完整主题 + 256 KiB 内热更新 CSS
python3 skills/agy-skin-studio/scripts/build_skin.py \
  --home bg-home.png --chat bg-chat.png \
  --sheet1 sheet1.png --sheet2 sheet2.png \
  --out-dir ./my-skin \
  --theme-id my-skin --theme-label "My Custom Skin"

# 校验主题清单、WCAG AA 对比度、资源体积、SVG XML 与 CSS 合法性
python3 skills/agy-skin-studio/scripts/verify_skin.py \
  --theme presets/jinx-shimmer/theme \
  --css presets/jinx-shimmer/powertools-custom.css
```

## 目录结构

```text
agy-skin-studio/
├── plugin.json                              # Antigravity 插件清单
├── assets/                                  # 仓库 Logo 与 16 帧预览图
├── skills/agy-skin-studio/
│   ├── SKILL.md                             # Skill 主工作流
│   ├── references/
│   │   ├── architecture.md                  # 双层架构与踩坑记录
│   │   └── prompt-recipes.md                # 全身壁纸与 4x2 序列帧 Prompt 模板
│   └── scripts/
│       ├── build_skin.py                    # 切图/抠图/靴底对齐/打包生成脚本
│       ├── verify_skin.py                   # 纯标准库校验脚本
│       └── install_preset.py                # 跨平台安全安装与备份脚本
└── presets/jinx-shimmer/                    # 开箱即用的金克丝微光紫晶预设
    ├── theme/
    └── powertools-custom.css
```

## English Quick Start

1. Clone this repository: `git clone https://github.com/duicym/agy-skin-studio.git && cd agy-skin-studio`
2. Apply the bundled preset: `python3 skills/agy-skin-studio/scripts/install_preset.py presets/jinx-shimmer`
3. Enable the theme under **Settings > Appearance > Preset**, and turn on **Custom CSS** (`pixel-mascots`) + **Composer Quota Halo** in **Agy Powertools**.
4. Read [`skills/agy-skin-studio/SKILL.md`](./skills/agy-skin-studio/SKILL.md) to build your own character skins using `scripts/build_skin.py` and `scripts/verify_skin.py`.

## 免责声明 & 协议

- 代码、脚本与 Skill 文档基于 [MIT License](./LICENSE) 开源。
- 内置 `presets/jinx-shimmer` 仅作为非商业同人视觉演示预设；《英雄联盟》/《双城之战》及金克丝角色版权归 Riot Games 所有。
