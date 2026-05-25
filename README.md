# Read Image — Claude Code 图像识别技能

> 让文本模型「看懂」截图：截图 → 粘贴 → AI 自动识别

## 这是什么

**Read Image** 是一个 Claude Code Agent Skill，通过集成 MiMo 视觉模型 API，让纯文本推理模型也能理解和分析图片内容。搭配一键截图工具，实现截图即问的流畅体验。

## 核心亮点

- **零门槛** — 截图后粘贴到 Claude 即可自动触发识别
- **视觉-推理分离** — 视觉理解与文本推理各自使用最优模型
- **零依赖** — Python 脚本仅用标准库（urllib + base64）
- **结构化输出** — 自动生成摘要、OCR、UI 元素、操作建议
- **会话缓存** — 同图后续提问不重复调用 API

## 快速安装

### 1. 安装 Skill

```bash
# 复制到 Claude Code 技能目录
cp -r read-image/ ~/.claude/skills/read-image/
```

### 2. 配置 API Key

在 `~/.claude/settings.json` 中添加：

```json
{
  "env": {
    "MIMO_API_KEY": "sk-你的密钥",
    "MIMO_BASE_URL": "https://api.xiaomimimo.com/v1",
    "MIMO_VISION_MODEL": "mimo-v2-omni"
  }
}
```

> 获取 Key：https://api.xiaomimimo.com

### 3. （可选）安装截图工具

```powershell
# 创建桌面快捷方式
$WshShell = New-Object -ComObject WScript.Shell
$Shortcut = $WshShell.CreateShortcut("$env:USERPROFILE\Desktop\Claude截图转读图.lnk")
$Shortcut.TargetPath = "powershell.exe"
$Shortcut.Arguments = "-NoProfile -ExecutionPolicy Bypass -File `"$env:USERPROFILE\.claude\paste-image-for-claude.ps1`""
$Shortcut.Save()
```

## 使用方式

```
截图 (Win+Shift+S) → 双击快捷方式 → 在 Claude 中 Ctrl+V → 自动识别
```

或直接告诉 Claude：

```
帮我看看这张图：C:\path\to\screenshot.png
```

## 文件结构

```
├── SKILL.md                       # Skill 定义
├── scripts/
│   └── read_image_mimo.py         # 核心识别脚本（纯标准库）
├── agents/
│   └── openai.yaml                # Agent 界面配置
└── tools/
    └── paste-image-for-claude.ps1 # 截图转粘贴工具
```

## 兼容性

任何兼容 OpenAI Chat Completions 协议的视觉模型均可使用：

```bash
export MIMO_BASE_URL="https://api.openai.com/v1"
export MIMO_VISION_MODEL="gpt-4o"
```

## 许可

MIT License
