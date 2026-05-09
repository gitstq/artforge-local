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

## 🎉 Introduction

**ArtForge Local** is a lightweight, fully local AI creative generation assistant. It supports text-to-image and image-to-image generation, based on Ollama and ComfyUI, requiring **no API keys** and running entirely on your local machine.

### 🌟 Why ArtForge Local?

| Traditional AI Tools | ArtForge Local |
|---|---|
| ❌ Requires cloud API, privacy concerns | ✅ 100% local operation, data never leaves your device |
| ❌ Expensive API fees | ✅ Completely free, no usage limits |
| ❌ Complex configuration | ✅ One-click startup, ready to use |
| ❌ Requires internet connection | ✅ Works offline, anytime, anywhere |

---

## ✨ Core Features

### 🖼️ **Text-to-Image Generation**
- 📝 Natural language description to high-quality images
- 🎯 AI-powered prompt optimization
- ⚡ Real-time preview and gallery management

### 🎨 **Image-to-Image Editing**
- 🖌️ Upload images for AI editing
- 🔄 Adjustable redraw strength
- ✨ Support for style transfer and content modification

### 💬 **AI Assistant Chat**
- 🤖 Intelligent dialogue based on local LLM
- 💡 Prompt optimization suggestions
- 📚 Creative inspiration and usage guidance

### 🔒 **Privacy First**
- 🛡️ All data processed locally
- 🔐 No cloud upload, no privacy leaks
- 💻 Works completely offline

### 🚀 **Easy to Use**
- 🌐 Modern Web interface
- 📱 Responsive design, supports mobile devices
- 🎛️ Intuitive parameter adjustment

---

## 🚀 Quick Start

### 📋 Requirements

- **Python** >= 3.8
- **Ollama** (for LLM support)
- **ComfyUI** (for image generation)

### 📦 Installation

#### 1️⃣ Install Ollama

```bash
# macOS / Linux
curl -fsSL https://ollama.com/install.sh | sh

# Windows
# Download from https://ollama.com/download
```

Pull the required models:
```bash
ollama pull llama3.2
ollama pull llava
```

#### 2️⃣ Install ComfyUI

```bash
git clone https://github.com/comfyanonymous/ComfyUI.git
cd ComfyUI
pip install -r requirements.txt
python main.py
```

Download the Stable Diffusion model and place it in the `ComfyUI/models/checkpoints/` directory.

#### 3️⃣ Install ArtForge Local

```bash
git clone https://github.com/gitstq/artforge-local.git
cd artforge-local

# Linux/macOS
chmod +x start.sh
./start.sh

# Windows
start.bat
```

Or install manually:
```bash
pip install -r requirements.txt
python main.py
```

### 🌐 Access

Open your browser and visit: **http://localhost:7860**

---

## 📖 Detailed Usage Guide

### Text-to-Image

1. Enter a description in the prompt box (e.g., "a cute cat sitting on a windowsill")
2. Adjust parameters (size, steps, CFG scale)
3. Click "Generate" and wait for the result
4. Download or save the generated image

### Image-to-Image

1. Switch to the "Image-to-Image" tab
2. Upload the image you want to edit
3. Enter an editing description
4. Adjust the redraw strength
5. Click "Edit Image"

### AI Chat

1. Switch to the "AI Chat" tab
2. Enter your question or creative needs
3. The AI will provide suggestions and guidance

---

## 💡 Design Philosophy

### Lightweight & Efficient
- Single-file Python implementation
- Minimal dependencies
- Fast startup

### Local First
- No reliance on cloud services
- Complete data control
- Works offline

### User-Friendly
- Intuitive interface design
- Rich visual feedback
- Detailed documentation

---

## 📦 Packaging & Deployment

### Docker Deployment

```bash
docker-compose up -d
```

Access: http://localhost:7860

### Manual Build

```bash
docker build -t artforge-local .
docker run -p 7860:7860 artforge-local
```

---

## 🤝 Contributing Guidelines

Welcome to contribute code or suggestions!

### Submitting Issues
- Use GitHub Issues to report bugs
- Provide detailed reproduction steps
- Include environment information

### Submitting PRs
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'feat: add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

## 🙏 Acknowledgments

- [Ollama](https://ollama.com/) - Local LLM runtime
- [ComfyUI](https://github.com/comfyanonymous/ComfyUI) - Powerful image generation UI
- [FastAPI](https://fastapi.tiangolo.com/) - Modern Web framework
- [Tailwind CSS](https://tailwindcss.com/) - Utility-first CSS framework

---

<div align="center">

**⭐ Star this repo if you find it helpful!**

Made with ❤️ by ArtForge Team

</div>
