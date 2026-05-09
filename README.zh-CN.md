<div align="center">

# 🎨 ArtForge Local

**本地AI艺术创作助手 | Local AI Art Creation Assistant**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Docker](https://img.shields.io/badge/Docker-Supported-blue.svg)](Dockerfile)

<p align="center">
  <a href="README.md">English</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.zh-TW.md">繁體中文</a>
</p>

<img src="https://raw.githubusercontent.com/gitstq/artforge-local/main/assets/preview.png" alt="ArtForge Local Preview" width="800">

</div>

---

## 🎉 项目介绍

**ArtForge Local** 是一款轻量级、纯本地的AI创意生成助手。支持文生图、图生图功能，基于Ollama和ComfyUI，**无需API Key**，完全在本地运行。

### 🌟 为什么选择 ArtForge Local？

| 传统AI工具 | ArtForge Local |
|---|---|
| ❌ 需要云端API，隐私担忧 | ✅ 100%本地运行，数据不出设备 |
| ❌ 昂贵的API费用 | ✅ 完全免费，无使用限制 |
| ❌ 复杂的配置流程 | ✅ 一键启动，开箱即用 |
| ❌ 需要网络连接 | ✅ 离线可用，随时随地创作 |

---

## ✨ 核心特性

### 🖼️ **文生图生成**
- 📝 自然语言描述生成高质量图片
- 🎯 AI智能优化提示词
- ⚡ 实时预览与画廊管理

### 🎨 **图生图编辑**
- 🖌️ 上传图片进行AI编辑
- 🔄 可调节的重绘强度
- ✨ 支持风格迁移和内容修改

### 💬 **AI助手对话**
- 🤖 基于本地大模型的智能对话
- 💡 提示词优化建议
- 📚 创意灵感和使用指导

### 🔒 **隐私优先**
- 🛡️ 所有数据本地处理
- 🔐 不上传云端，无隐私泄露
- 💻 完全离线可用

### 🚀 **简单易用**
- 🌐 现代化Web界面
- 📱 响应式设计，支持移动端
- 🎛️ 直观的参数调节

---

## 🚀 快速开始

### 📋 环境要求

- **Python** >= 3.8
- **Ollama**（用于大语言模型）
- **ComfyUI**（用于图像生成）

### 📦 安装步骤

#### 1️⃣ 安装 Ollama

```bash
# macOS / Linux
curl -fsSL https://ollama.com/install.sh | sh

# Windows
# 从 https://ollama.com/download 下载安装
```

拉取所需模型：
```bash
ollama pull llama3.2
ollama pull llava
```

#### 2️⃣ 安装 ComfyUI

```bash
git clone https://github.com/comfyanonymous/ComfyUI.git
cd ComfyUI
pip install -r requirements.txt
python main.py
```

下载 Stable Diffusion 模型并放入 `ComfyUI/models/checkpoints/` 目录。

#### 3️⃣ 安装 ArtForge Local

```bash
git clone https://github.com/gitstq/artforge-local.git
cd artforge-local

# Linux/macOS
chmod +x start.sh
./start.sh

# Windows
start.bat
```

或手动安装：
```bash
pip install -r requirements.txt
python main.py
```

### 🌐 访问应用

打开浏览器访问：**http://localhost:7860**

---

## 📖 详细使用指南

### 文生图

1. 在提示词框中输入描述（如："一只可爱的橘猫坐在窗台上"）
2. 调整参数（尺寸、步数、CFG比例）
3. 点击"开始生成"，等待结果
4. 下载或保存生成的图片

### 图生图

1. 切换到"图生图"标签页
2. 上传要编辑的图片
3. 输入编辑描述
4. 调整重绘强度
5. 点击"编辑图片"

### AI对话

1. 切换到"AI对话"标签页
2. 输入问题或创意需求
3. AI会提供建议和引导

---

## 💡 设计思路

### 轻量高效
- 单文件Python实现
- 依赖最少
- 启动快速

### 本地优先
- 不依赖云服务
- 数据完全自主
- 离线可用

### 用户友好
- 直观的界面设计
- 丰富的视觉反馈
- 完善的文档

---

## 📦 打包与部署

### Docker 部署

```bash
docker-compose up -d
```

访问：http://localhost:7860

### 手动构建

```bash
docker build -t artforge-local .
docker run -p 7860:7860 artforge-local
```

---

## 🤝 贡献指南

欢迎贡献代码或提出建议！

### 提交 Issue
- 使用 GitHub Issues 报告 Bug
- 提供详细的复现步骤
- 包含环境信息

### 提交 PR
1. Fork 本仓库
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 打开 Pull Request

---

## 📄 开源协议

本项目采用 [MIT 协议](LICENSE) 开源。

---

## 🙏 致谢

- [Ollama](https://ollama.com/) - 本地大语言模型运行环境
- [ComfyUI](https://github.com/comfyanonymous/ComfyUI) - 强大的图像生成界面
- [FastAPI](https://fastapi.tiangolo.com/) - 现代Web框架
- [Tailwind CSS](https://tailwindcss.com/) - 实用优先的CSS框架

---

<div align="center">

**⭐ 如果这个项目对你有帮助，请给个 Star！**

Made with ❤️ by ArtForge Team

</div>
