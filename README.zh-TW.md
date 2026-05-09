<div align="center">

# 🎨 ArtForge Local

**本地AI藝術創作助手 | Local AI Art Creation Assistant**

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

## 🎉 專案介紹

**ArtForge Local** 是一款輕量級、純本地的AI創意生成助手。支援文生圖、圖生圖功能，基於Ollama和ComfyUI，**無需API Key**，完全在本地運行。

### 🌟 為什麼選擇 ArtForge Local？

| 傳統AI工具 | ArtForge Local |
|---|---|
| ❌ 需要雲端API，隱私擔憂 | ✅ 100%本地運行，資料不出設備 |
| ❌ 昂貴的API費用 | ✅ 完全免費，無使用限制 |
| ❌ 複雜的配置流程 | ✅ 一鍵啟動，開箱即用 |
| ❌ 需要網路連接 | ✅ 離線可用，隨時隨地創作 |

---

## ✨ 核心特性

### 🖼️ **文生圖生成**
- 📝 自然語言描述生成高品質圖片
- 🎯 AI智慧優化提示詞
- ⚡ 即時預覽與畫廊管理

### 🎨 **圖生圖編輯**
- 🖌️ 上傳圖片進行AI編輯
- 🔄 可調節的重繪強度
- ✨ 支援風格遷移和內容修改

### 💬 **AI助手對話**
- 🤖 基於本地大模型的智慧對話
- 💡 提示詞優化建議
- 📚 創意靈感和使用指導

### 🔒 **隱私優先**
- 🛡️ 所有資料本地處理
- 🔐 不上傳雲端，無隱私洩露
- 💻 完全離線可用

### 🚀 **簡單易用**
- 🌐 現代化Web介面
- 📱 響應式設計，支援行動裝置
- 🎛️ 直觀的參數調節

---

## 🚀 快速開始

### 📋 環境要求

- **Python** >= 3.8
- **Ollama**（用於大語言模型）
- **ComfyUI**（用於圖像生成）

### 📦 安裝步驟

#### 1️⃣ 安裝 Ollama

```bash
# macOS / Linux
curl -fsSL https://ollama.com/install.sh | sh

# Windows
# 從 https://ollama.com/download 下載安裝
```

拉取所需模型：
```bash
ollama pull llama3.2
ollama pull llava
```

#### 2️⃣ 安裝 ComfyUI

```bash
git clone https://github.com/comfyanonymous/ComfyUI.git
cd ComfyUI
pip install -r requirements.txt
python main.py
```

下載 Stable Diffusion 模型並放入 `ComfyUI/models/checkpoints/` 目錄。

#### 3️⃣ 安裝 ArtForge Local

```bash
git clone https://github.com/gitstq/artforge-local.git
cd artforge-local

# Linux/macOS
chmod +x start.sh
./start.sh

# Windows
start.bat
```

或手動安裝：
```bash
pip install -r requirements.txt
python main.py
```

### 🌐 訪問應用

打開瀏覽器訪問：**http://localhost:7860**

---

## 📖 詳細使用指南

### 文生圖

1. 在提示詞框中輸入描述（如："一隻可愛的橘貓坐在窗台上"）
2. 調整參數（尺寸、步數、CFG比例）
3. 點擊"開始生成"，等待結果
4. 下載或保存生成的圖片

### 圖生圖

1. 切換到"圖生圖"標籤頁
2. 上傳要編輯的圖片
3. 輸入編輯描述
4. 調整重繪強度
5. 點擊"編輯圖片"

### AI對話

1. 切換到"AI對話"標籤頁
2. 輸入問題或創意需求
3. AI會提供建議和引導

---

## 💡 設計理念

### 輕量高效
- 單文件Python實現
- 依賴最少
- 啟動快速

### 本地優先
- 不依賴雲端服務
- 資料完全自主
- 離線可用

### 用戶友好
- 直觀的介面設計
- 豐富的視覺回饋
- 完善的文件

---

## 📦 打包與部署

### Docker 部署

```bash
docker-compose up -d
```

訪問：http://localhost:7860

### 手動構建

```bash
docker build -t artforge-local .
docker run -p 7860:7860 artforge-local
```

---

## 🤝 貢獻指南

歡迎貢獻代碼或提出建議！

### 提交 Issue
- 使用 GitHub Issues 報告 Bug
- 提供詳細的復現步驟
- 包含環境資訊

### 提交 PR
1. Fork 本倉庫
2. 建立功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'feat: add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 開啟 Pull Request

---

## 📄 開源協議

本專案採用 [MIT 協議](LICENSE) 開源。

---

## 🙏 致謝

- [Ollama](https://ollama.com/) - 本地大語言模型運行環境
- [ComfyUI](https://github.com/comfyanonymous/ComfyUI) - 強大的圖像生成介面
- [FastAPI](https://fastapi.tiangolo.com/) - 現代Web框架
- [Tailwind CSS](https://tailwindcss.com/) - 實用優先的CSS框架

---

<div align="center">

**⭐ 如果這個專案對你有幫助，請給個 Star！**

Made with ❤️ by ArtForge Team

</div>
