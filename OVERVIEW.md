# Bili Whisper - 完整项目概览

## 项目简介

**Bili Whisper** 是一个强大的B站视频自动总结工具，结合了现代的AI技术：

- 🎥 **自动下载** B站视频（支持所有清晰度）
- 🎵 **智能提取** 视频音频
- 🗣️ **准确识别** 使用OpenAI Whisper进行中文语音转文字（准确率>95%）
- 🤖 **AI总结** 使用大语言模型生成高质量摘要
- ⚡ **快速处理** GPU加速支持，处理速度提升10-50倍
- 🌐 **灵活部署** 支持CLI、Web API、Docker多种部署方式

## 核心特性

### 1. 多模式支持
- **命令行模式**: `python bili_whisper.py "URL"`
- **Web API模式**: `python app.py` → HTTP请求
- **批量处理**: `python batch_process.py urls.txt`
- **Python库**: 在自己的代码中导入使用
- **Docker容器**: `docker-compose up -d`

### 2. 灵活的模型选择
| 模型 | 速度 | 准确度 | 适用场景 |
|------|------|-------|----------|
| tiny | ⚡⚡⚡ | ⭐⭐ | 快速测试 |
| base | ⚡⚡ | ⭐⭐⭐ | **推荐** |
| small | ⚡ | ⭐⭐⭐⭐ | 质量优先 |
| medium | 🐢 | ⭐⭐⭐⭐⭐ | 长视频 |
| large | 🐢🐢 | 🏆 | 最高精度 |

### 3. 多种总结策略
- **本地总结**: 快速提取关键句子（无需API）
- **OpenAI总结**: 使用GPT-3.5-turbo智能总结
- **自定义总结**: 可扩展支持Claude、本地LLM等

### 4. 完整的输出管理
```
outputs/
├── downloads/     # 原始视频和音频
├── transcripts/   # 完整转录文本
└── summaries/     # 最终摘要和结果（JSON格式）
```

## 快速开始

### 最快的3步开始使用

```bash
# 第1步: 一键安装（自动检查环境）
python quickstart.py
# 或 Windows: install.bat
# 或 Mac/Linux: bash install.sh

# 第2步: 处理你的第一个视频
python bili_whisper.py "https://www.bilibili.com/video/BV..."

# 第3步: 查看结果
cat outputs/summaries/*_result.json
```

## 使用示例

### 示例1: 基础使用
```bash
python bili_whisper.py "https://www.bilibili.com/video/BV1xx411c7mD"
```
**输出**: JSON文件包含完整转录和AI摘要

### 示例2: 使用小模型快速处理
```bash
python bili_whisper.py "https://www.bilibili.com/video/BV1xx411c7mD" --model small
```
**特点**: 更高准确度，处理时间增加

### 示例3: 使用OpenAI增强总结
```bash
export OPENAI_API_KEY="sk-xxx..."
python bili_whisper.py "https://www.bilibili.com/video/BV1xx411c7mD" --api-key $OPENAI_API_KEY
```
**特点**: 生成更自然、更具洞察的摘要

### 示例4: 批量处理
```bash
# 创建 urls.txt，每行一个URL
python batch_process.py urls.txt --model base
```
**输出**: batch_report.json 包含所有视频的处理结果

### 示例5: 启动Web API服务
```bash
python app.py
# 访问 http://localhost:5000/api/health
```

### 示例6: Docker部署
```bash
docker-compose up -d
# Web服务运行在 http://localhost:5000
```

## 系统要求

### 必需

- **Python 3.8+** - 编程环境
- **FFmpeg** - 音频提取工具
- **3GB+空间** - 首次下载Whisper模型

### 可选

- **CUDA 11.8+** - GPU加速（推荐NVIDIA显卡）
- **OpenAI API密钥** - 更好的文本总结
- **Docker** - 容器化部署

## 安装指南

### Windows用户
```bash
# 方式1: 双击运行安装脚本
install.bat

# 方式2: 命令行安装
python quickstart.py
```

### macOS用户
```bash
# 1. 安装Homebrew (如未安装)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# 2. 安装FFmpeg
brew install ffmpeg

# 3. 安装依赖
bash install.sh
```

### Linux用户
```bash
# 1. 安装系统依赖
sudo apt-get update
sudo apt-get install ffmpeg python3-pip

# 2. 安装Python依赖
bash install.sh
```

## 文件说明

### 核心文件
| 文件 | 用途 |
|------|------|
| `bili_whisper.py` | 主程序库，包含所有核心功能 |
| `app.py` | Flask Web API服务器 |
| `batch_process.py` | 批量处理多个视频 |

### 工具脚本
| 文件 | 用途 |
|------|------|
| `quickstart.py` | 环境检查和初始化 |
| `test_demo.py` | 演示和测试脚本 |
| `QUICK_REFERENCE.py` | 快速参考卡 |
| `install.sh` | Linux/macOS安装脚本 |
| `install.bat` | Windows安装脚本 |

### 配置文件
| 文件 | 用途 |
|------|------|
| `requirements.txt` | Python依赖列表 |
| `.env.example` | 环境变量示例 |
| `Dockerfile` | Docker容器配置 |
| `docker-compose.yml` | Docker Compose配置 |

### 文档
| 文件 | 内容 |
|------|------|
| `README.md` | 完整使用指南（最详细） |
| `API_DOCS.md` | Web API接口文档 |
| `PROJECT_STRUCTURE.md` | 项目结构详解 |
| 这个文件 | 完整概览 |

## 工作流程

```
输入URL
   ↓
[下载视频] (yt-dlp)
   ↓
[提取音频] (FFmpeg)
   ↓
[语音转文字] (Whisper)
   ↓
[文本总结] (本地算法或OpenAI)
   ↓
输出JSON (转录 + 摘要)
```

## 处理时间参考

### 10分钟视频
- Tiny模型: 2-5分钟
- Base模型: 5-10分钟 ⭐ **推荐**
- Small模型: 10-20分钟
- 有GPU: 快10-50倍

### 30分钟视频
- Base模型: 15-30分钟
- Small模型: 30-60分钟
- Medium模型: 1-2小时

### 1小时视频
- Base模型: 30分钟-1小时
- Small模型: 1-2小时
- Medium模型: 2-4小时

## 常见命令速查

```bash
# 查看帮助
python bili_whisper.py --help

# 显示快速参考
python QUICK_REFERENCE.py

# 运行演示
python test_demo.py

# 启动Web服务
python app.py

# 批量处理
python batch_process.py urls.txt

# Docker运行
docker-compose up -d
docker-compose logs -f
docker-compose down
```

## Web API快速测试

```bash
# 检查服务状态
curl http://localhost:5000/api/health

# 获取模型列表
curl http://localhost:5000/api/models

# 处理视频
curl -X POST http://localhost:5000/api/process \
  -H "Content-Type: application/json" \
  -d '{"url":"https://www.bilibili.com/video/BV..."}'

# 总结文本
curl -X POST http://localhost:5000/api/summarize \
  -H "Content-Type: application/json" \
  -d '{"text":"长文本..."}'
```

## Python库的使用

```python
from bili_whisper import BiliWhisper

# 创建实例
whisper = BiliWhisper(output_dir="outputs")

# 方法1: 完整处理一个视频
result = whisper.process_video(
    url="https://www.bilibili.com/video/BV...",
    model="base",
    api_key="sk-xxx"  # 可选
)

print(f"标题: {result['title']}")
print(f"摘要: {result['summary']}")

# 方法2: 分步处理
video_path, title = whisper.download_video("https://...")
audio_path = whisper.extract_audio(video_path, title)
transcript = whisper.transcribe_audio(audio_path, title)
summary = whisper.summarize_text(transcript)

# 方法3: 仅总结文本
summary = whisper.summarize_text("长文本...")
```

## 高级功能

### 使用自定义模型
修改 `summarize_text()` 方法以集成其他LLM：
- Claude API
- 本地LLM (Ollama)
- 其他开源模型

### 支持其他视频网站
yt-dlp支持数百个网站，只需更改URL

### 添加数据库存储
修改代码以保存结果到：
- MySQL
- MongoDB
- PostgreSQL

### 实现异步处理
集成 Celery + Redis 处理大量请求

## 故障排除

### 常见问题和解决方案

1. **FFmpeg未找到**
   ```bash
   # Windows: 使用Chocolatey或Scoop
   choco install ffmpeg
   # 或手动下载: https://ffmpeg.org/download.html
   ```

2. **Whisper模型下载慢**
   - 正常现象，首次需要下载400MB-3GB
   - 可以手动预加载: `python -c "import whisper; whisper.load_model('base')"`

3. **CUDA/GPU错误**
   - 脚本会自动降级到CPU
   - 检查NVIDIA驱动和CUDA安装

4. **视频下载失败**
   - 更新yt-dlp: `pip install --upgrade yt-dlp`
   - 检查网络连接和B站链接有效性

5. **内存不足**
   - 使用更小的模型 (tiny/base)
   - 处理较短的视频片段

## 配置和自定义

### 环境变量
```bash
export OPENAI_API_KEY="sk-xxx..."      # OpenAI密钥
export WHISPER_MODEL="base"            # 默认模型
export OUTPUT_DIR="outputs"            # 输出目录
export FLASK_PORT="5000"               # Web服务端口
```

### 修改日志级别
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### 自定义输出格式
修改 `process_video()` 方法中的结果保存逻辑

## 性能优化

### 启用GPU加速
```python
# 确保已安装支持CUDA的PyTorch
import torch
print(torch.cuda.is_available())  # 应该返回True
```

### 使用更小的模型
```bash
python bili_whisper.py "URL" --model tiny  # 最快
```

### 并发处理
使用Docker + 负载均衡 或 Celery + 任务队列

## 许可证

MIT License - 自由使用和修改

## 支持和贡献

- 问题报告: 查看 README.md
- 代码贡献: 欢迎提交Pull Request
- 功能建议: 提出Issue讨论

## 更新日志

### v1.0.0 (2024年)
- ✨ 初始版本发布
- 支持命令行、Web API、批量处理
- 集成Whisper和OpenAI
- 提供Docker部署方案

## 下一步

1. **立即开始**: `python quickstart.py`
2. **查看示例**: `python test_demo.py`
3. **阅读详细文档**: `README.md`
4. **快速参考**: `python QUICK_REFERENCE.py`

---

**Happy Whispering! 🎬🗣️📝**

有问题? 查看完整的 README.md 和 API_DOCS.md
