#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
CreativeForge - 本地AI创意生成助手
Local AI Creative Generation Assistant

一个轻量级的本地AI创意生成工具，支持文生图、图生图，
基于Ollama和ComfyUI，无需API Key，完全本地运行。

作者: CreativeForge Team
许可证: MIT
"""

import os
import sys
import json
import asyncio
import base64
import io
import uuid
import time
from pathlib import Path
from typing import Optional, Dict, Any, List
from datetime import datetime
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, BackgroundTasks, UploadFile, File, Form
from fastapi.responses import FileResponse, StreamingResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
import httpx
from pydantic import BaseModel

# 配置
APP_NAME = "CreativeForge"
APP_VERSION = "1.0.0"
DEFAULT_HOST = "0.0.0.0"
DEFAULT_PORT = 7860

# 路径配置
BASE_DIR = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

# Ollama和ComfyUI配置
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
COMFYUI_HOST = os.getenv("COMFYUI_HOST", "http://localhost:8188")


# ==================== 数据模型 ====================

class GenerateRequest(BaseModel):
    """生成请求模型"""
    prompt: str
    negative_prompt: str = ""
    width: int = 512
    height: int = 512
    steps: int = 20
    cfg_scale: float = 7.0
    seed: int = -1
    model: str = "llava"


class ImageEditRequest(BaseModel):
    """图片编辑请求模型"""
    prompt: str
    image_path: str
    strength: float = 0.75
    steps: int = 20


class ChatRequest(BaseModel):
    """聊天请求模型"""
    message: str
    model: str = "llama3.2"
    history: List[Dict[str, str]] = []


class SystemStatus(BaseModel):
    """系统状态模型"""
    ollama_connected: bool
    comfyui_connected: bool
    ollama_models: List[str]
    version: str


# ==================== 核心服务 ====================

class CreativeForgeService:
    """CreativeForge核心服务"""
    
    def __init__(self):
        self.ollama_client = httpx.AsyncClient(base_url=OLLAMA_HOST, timeout=60.0)
        self.comfyui_client = httpx.AsyncClient(base_url=COMFYUI_HOST, timeout=300.0)
        self.output_dir = OUTPUT_DIR
        
    async def check_ollama(self) -> bool:
        """检查Ollama连接状态"""
        try:
            response = await self.ollama_client.get("/api/tags")
            return response.status_code == 200
        except:
            return False
    
    async def check_comfyui(self) -> bool:
        """检查ComfyUI连接状态"""
        try:
            response = await self.comfyui_client.get("/system_stats")
            return response.status_code == 200
        except:
            return False
    
    async def get_ollama_models(self) -> List[str]:
        """获取可用的Ollama模型列表"""
        try:
            response = await self.ollama_client.get("/api/tags")
            if response.status_code == 200:
                data = response.json()
                return [model["name"] for model in data.get("models", [])]
        except:
            pass
        return []
    
    async def chat(self, request: ChatRequest) -> Dict[str, Any]:
        """与AI模型对话"""
        try:
            payload = {
                "model": request.model,
                "messages": request.history + [{"role": "user", "content": request.message}],
                "stream": False
            }
            response = await self.ollama_client.post("/api/chat", json=payload)
            if response.status_code == 200:
                data = response.json()
                return {
                    "success": True,
                    "response": data.get("message", {}).get("content", ""),
                    "model": request.model
                }
            else:
                return {"success": False, "error": f"Ollama返回错误: {response.status_code}"}
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def enhance_prompt(self, user_prompt: str) -> str:
        """使用LLM优化生成提示词"""
        try:
            system_prompt = """你是一个专业的AI绘画提示词优化专家。请将用户的简单描述转换为高质量的Stable Diffusion提示词。

规则：
1. 保留用户的核心意图
2. 添加质量标签：masterpiece, best quality, highly detailed, 8k uhd
3. 添加风格描述：photorealistic, cinematic lighting, professional photography
4. 输出只包含优化后的英文提示词，不要解释

示例：
用户：一只猫
输出：masterpiece, best quality, highly detailed, 8k uhd, photorealistic, a cute cat sitting on a windowsill, soft natural lighting, cinematic composition, professional photography"""

            payload = {
                "model": "llama3.2",
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"请优化以下提示词：{user_prompt}"}
                ],
                "stream": False
            }
            response = await self.ollama_client.post("/api/chat", json=payload)
            if response.status_code == 200:
                data = response.json()
                enhanced = data.get("message", {}).get("content", user_prompt)
                # 清理输出
                enhanced = enhanced.strip().strip('"').strip("'")
                return enhanced if enhanced else user_prompt
        except:
            pass
        return f"masterpiece, best quality, highly detailed, {user_prompt}"
    
    async def generate_image(self, request: GenerateRequest) -> Dict[str, Any]:
        """生成图片"""
        try:
            # 优化提示词
            enhanced_prompt = await self.enhance_prompt(request.prompt)
            
            # 构建ComfyUI工作流
            workflow = self._build_txt2img_workflow(
                prompt=enhanced_prompt,
                negative_prompt=request.negative_prompt,
                width=request.width,
                height=request.height,
                steps=request.steps,
                cfg=request.cfg_scale,
                seed=request.seed if request.seed > 0 else int(time.time())
            )
            
            # 提交到ComfyUI
            response = await self.comfyui_client.post("/prompt", json={"prompt": workflow})
            if response.status_code != 200:
                return {"success": False, "error": f"ComfyUI提交失败: {response.status_code}"}
            
            prompt_data = response.json()
            prompt_id = prompt_data.get("prompt_id")
            
            if not prompt_id:
                return {"success": False, "error": "未获取到任务ID"}
            
            # 等待生成完成并获取结果
            image_path = await self._wait_for_image(prompt_id)
            
            if image_path and os.path.exists(image_path):
                # 复制到输出目录
                filename = f"generated_{int(time.time())}_{uuid.uuid4().hex[:8]}.png"
                output_path = self.output_dir / filename
                
                with open(image_path, "rb") as src:
                    with open(output_path, "wb") as dst:
                        dst.write(src.read())
                
                return {
                    "success": True,
                    "image_path": str(output_path),
                    "filename": filename,
                    "prompt": enhanced_prompt
                }
            else:
                return {"success": False, "error": "图片生成失败或超时"}
                
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    async def edit_image(self, request: ImageEditRequest) -> Dict[str, Any]:
        """编辑图片（图生图）"""
        try:
            # 读取原始图片
            image_path = Path(request.image_path)
            if not image_path.exists():
                return {"success": False, "error": "原始图片不存在"}
            
            with open(image_path, "rb") as f:
                image_data = base64.b64encode(f.read()).decode()
            
            # 优化提示词
            enhanced_prompt = await self.enhance_prompt(request.prompt)
            
            # 构建图生图工作流
            workflow = self._build_img2img_workflow(
                prompt=enhanced_prompt,
                image_data=image_data,
                strength=request.strength,
                steps=request.steps
            )
            
            # 提交到ComfyUI
            response = await self.comfyui_client.post("/prompt", json={"prompt": workflow})
            if response.status_code != 200:
                return {"success": False, "error": f"ComfyUI提交失败: {response.status_code}"}
            
            prompt_data = response.json()
            prompt_id = prompt_data.get("prompt_id")
            
            if not prompt_id:
                return {"success": False, "error": "未获取到任务ID"}
            
            # 等待生成完成
            image_path = await self._wait_for_image(prompt_id)
            
            if image_path and os.path.exists(image_path):
                filename = f"edited_{int(time.time())}_{uuid.uuid4().hex[:8]}.png"
                output_path = self.output_dir / filename
                
                with open(image_path, "rb") as src:
                    with open(output_path, "wb") as dst:
                        dst.write(src.read())
                
                return {
                    "success": True,
                    "image_path": str(output_path),
                    "filename": filename,
                    "prompt": enhanced_prompt
                }
            else:
                return {"success": False, "error": "图片编辑失败或超时"}
                
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def _build_txt2img_workflow(self, prompt: str, negative_prompt: str, 
                                 width: int, height: int, steps: int, 
                                 cfg: float, seed: int) -> Dict:
        """构建文生图ComfyUI工作流"""
        return {
            "1": {
                "inputs": {"ckpt_name": "v1-5-pruned-emaonly.safetensors"},
                "class_type": "CheckpointLoaderSimple"
            },
            "2": {
                "inputs": {"text": prompt, "clip": ["1", 1]},
                "class_type": "CLIPTextEncode"
            },
            "3": {
                "inputs": {"text": negative_prompt, "clip": ["1", 1]},
                "class_type": "CLIPTextEncode"
            },
            "4": {
                "inputs": {
                    "width": width,
                    "height": height,
                    "batch_size": 1
                },
                "class_type": "EmptyLatentImage"
            },
            "5": {
                "inputs": {
                    "seed": seed,
                    "steps": steps,
                    "cfg": cfg,
                    "sampler_name": "euler_ancestral",
                    "scheduler": "normal",
                    "denoise": 1.0,
                    "model": ["1", 0],
                    "positive": ["2", 0],
                    "negative": ["3", 0],
                    "latent_image": ["4", 0]
                },
                "class_type": "KSampler"
            },
            "6": {
                "inputs": {"samples": ["5", 0], "vae": ["1", 2]},
                "class_type": "VAEDecode"
            },
            "7": {
                "inputs": {"filename_prefix": "CreativeForge", "images": ["6", 0]},
                "class_type": "SaveImage"
            }
        }
    
    def _build_img2img_workflow(self, prompt: str, image_data: str,
                                 strength: float, steps: int) -> Dict:
        """构建图生图ComfyUI工作流"""
        return {
            "1": {
                "inputs": {"ckpt_name": "v1-5-pruned-emaonly.safetensors"},
                "class_type": "CheckpointLoaderSimple"
            },
            "2": {
                "inputs": {"text": prompt, "clip": ["1", 1]},
                "class_type": "CLIPTextEncode"
            },
            "3": {
                "inputs": {"text": "", "clip": ["1", 1]},
                "class_type": "CLIPTextEncode"
            },
            "4": {
                "inputs": {"image": image_data},
                "class_type": "LoadImageFromBase64"
            },
            "5": {
                "inputs": {"pixels": ["4", 0], "vae": ["1", 2]},
                "class_type": "VAEEncode"
            },
            "6": {
                "inputs": {
                    "seed": int(time.time()),
                    "steps": steps,
                    "cfg": 7.0,
                    "sampler_name": "euler_ancestral",
                    "scheduler": "normal",
                    "denoise": strength,
                    "model": ["1", 0],
                    "positive": ["2", 0],
                    "negative": ["3", 0],
                    "latent_image": ["5", 0]
                },
                "class_type": "KSampler"
            },
            "7": {
                "inputs": {"samples": ["6", 0], "vae": ["1", 2]},
                "class_type": "VAEDecode"
            },
            "8": {
                "inputs": {"filename_prefix": "CreativeForge_Edit", "images": ["7", 0]},
                "class_type": "SaveImage"
            }
        }
    
    async def _wait_for_image(self, prompt_id: str, timeout: int = 300) -> Optional[str]:
        """等待ComfyUI生成完成并返回图片路径"""
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            try:
                # 检查历史记录
                response = await self.comfyui_client.get(f"/history/{prompt_id}")
                if response.status_code == 200:
                    history = response.json()
                    if prompt_id in history:
                        outputs = history[prompt_id].get("outputs", {})
                        for node_id, node_output in outputs.items():
                            if "images" in node_output:
                                images = node_output["images"]
                                if images:
                                    # 构建图片路径
                                    image_filename = images[0]["filename"]
                                    subfolder = images[0].get("subfolder", "")
                                    
                                    # 尝试获取图片
                                    img_response = await self.comfyui_client.get(
                                        f"/view?filename={image_filename}&subfolder={subfolder}"
                                    )
                                    if img_response.status_code == 200:
                                        # 保存临时文件
                                        temp_path = self.output_dir / f"temp_{prompt_id}.png"
                                        with open(temp_path, "wb") as f:
                                            f.write(img_response.content)
                                        return str(temp_path)
                        
                        # 检查是否完成
                        status = history[prompt_id].get("status", {})
                        if status.get("completed"):
                            break
                
                await asyncio.sleep(1)
            except Exception as e:
                print(f"等待图片时出错: {e}")
                await asyncio.sleep(1)
        
        return None
    
    async def get_gallery(self, limit: int = 50) -> List[Dict[str, Any]]:
        """获取生成的图片画廊"""
        images = []
        
        for file_path in sorted(self.output_dir.glob("*.png"), key=lambda x: x.stat().st_mtime, reverse=True):
            if file_path.name.startswith("temp_"):
                continue
            
            stat = file_path.stat()
            images.append({
                "filename": file_path.name,
                "path": str(file_path),
                "created": datetime.fromtimestamp(stat.st_mtime).isoformat(),
                "size": stat.st_size
            })
            
            if len(images) >= limit:
                break
        
        return images


# 全局服务实例
service = CreativeForgeService()


# ==================== FastAPI应用 ====================

@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    # 启动时检查
    print(f"🚀 {APP_NAME} v{APP_VERSION} 启动中...")
    print(f"📁 输出目录: {OUTPUT_DIR}")
    print(f"🤖 Ollama: {OLLAMA_HOST}")
    print(f"🎨 ComfyUI: {COMFYUI_HOST}")
    yield
    # 关闭时清理
    await service.ollama_client.aclose()
    await service.comfyui_client.aclose()
    print(f"👋 {APP_NAME} 已关闭")


app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="本地AI创意生成助手 - Local AI Creative Generation Assistant",
    lifespan=lifespan
)

# CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==================== API路由 ====================

@app.get("/", response_class=HTMLResponse)
async def root():
    """返回主页面"""
    html_content = (BASE_DIR / "static" / "index.html").read_text(encoding="utf-8")
    return HTMLResponse(content=html_content)


@app.get("/api/status")
async def get_status() -> SystemStatus:
    """获取系统状态"""
    ollama_connected = await service.check_ollama()
    comfyui_connected = await service.check_comfyui()
    ollama_models = await service.get_ollama_models()
    
    return SystemStatus(
        ollama_connected=ollama_connected,
        comfyui_connected=comfyui_connected,
        ollama_models=ollama_models,
        version=APP_VERSION
    )


@app.post("/api/chat")
async def chat(request: ChatRequest):
    """AI对话"""
    result = await service.chat(request)
    if not result.get("success"):
        raise HTTPException(status_code=500, detail=result.get("error", "未知错误"))
    return result


@app.post("/api/generate")
async def generate_image(request: GenerateRequest):
    """生成图片"""
    result = await service.generate_image(request)
    if not result.get("success"):
        raise HTTPException(status_code=500, detail=result.get("error", "生成失败"))
    return result


@app.post("/api/edit")
async def edit_image(request: ImageEditRequest):
    """编辑图片"""
    result = await service.edit_image(request)
    if not result.get("success"):
        raise HTTPException(status_code=500, detail=result.get("error", "编辑失败"))
    return result


@app.post("/api/upload")
async def upload_image(file: UploadFile = File(...)):
    """上传图片"""
    try:
        filename = f"upload_{int(time.time())}_{uuid.uuid4().hex[:8]}.png"
        file_path = OUTPUT_DIR / filename
        
        content = await file.read()
        with open(file_path, "wb") as f:
            f.write(content)
        
        return {
            "success": True,
            "filename": filename,
            "path": str(file_path)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/gallery")
async def get_gallery(limit: int = 50):
    """获取画廊"""
    return await service.get_gallery(limit)


@app.get("/api/image/{filename}")
async def get_image(filename: str):
    """获取图片"""
    file_path = OUTPUT_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="图片不存在")
    return FileResponse(file_path)


@app.delete("/api/image/{filename}")
async def delete_image(filename: str):
    """删除图片"""
    file_path = OUTPUT_DIR / filename
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="图片不存在")
    
    try:
        file_path.unlink()
        return {"success": True, "message": "图片已删除"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ==================== 静态文件 ====================

# 创建静态文件目录
STATIC_DIR = BASE_DIR / "static"
STATIC_DIR.mkdir(exist_ok=True)

# 挂载静态文件
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
app.mount("/outputs", StaticFiles(directory=OUTPUT_DIR), name="outputs")


# ==================== 主入口 ====================

def main():
    """主入口函数"""
    import uvicorn
    
    host = os.getenv("HOST", DEFAULT_HOST)
    port = int(os.getenv("PORT", DEFAULT_PORT))
    
    print(f"""
╔══════════════════════════════════════════════════════════╗
║                    CreativeForge                         ║
║         本地AI创意生成助手 - Local AI Creative           ║
║                    版本 {APP_VERSION}                      ║
╠══════════════════════════════════════════════════════════╣
║  🌐 访问地址: http://localhost:{port}                     ║
║  📁 输出目录: {OUTPUT_DIR}          ║
║  🤖 Ollama:  {OLLAMA_HOST}        ║
║  🎨 ComfyUI: {COMFYUI_HOST}        ║
╚══════════════════════════════════════════════════════════╝
    """)
    
    uvicorn.run(app, host=host, port=port, log_level="info")


if __name__ == "__main__":
    main()
