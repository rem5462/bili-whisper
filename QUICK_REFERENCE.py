#!/usr/bin/env python3
"""
快速参考 - 常用命令速查表
"""

QUICK_REFERENCE = """
╔════════════════════════════════════════════════════════════════════════════════╗
║                    Bili Whisper - 快速参考卡                                   ║
╚════════════════════════════════════════════════════════════════════════════════╝

📋 目录结构
├── bili_whisper.py        主程序（命令行工具）
├── app.py                 Web API服务器
├── batch_process.py       批量处理工具
├── quickstart.py          初始化和安装
├── test_demo.py           演示和测试
└── outputs/               输出目录（自动创建）

════════════════════════════════════════════════════════════════════════════════

⚡ 快速开始

1️⃣  首次运行 - 安装依赖
    python quickstart.py

2️⃣  处理单个视频
    python bili_whisper.py "https://www.bilibili.com/video/BV..."

3️⃣  指定模型（推荐：tiny/base/small）
    python bili_whisper.py "URL" --model small

4️⃣  使用OpenAI总结（需要API密钥）
    python bili_whisper.py "URL" --api-key sk-xxx...

════════════════════════════════════════════════════════════════════════════════

🎯 常见任务

【单个视频处理】
python bili_whisper.py "https://www.bilibili.com/video/BV1xx411c7mD"

【快速处理（推荐）】
python bili_whisper.py "URL" --model base

【高精度处理】
python bili_whisper.py "URL" --model small

【批量处理多个视频】
1. 编辑 urls.txt，每行一个URL
2. python batch_process.py urls.txt

【启动Web API服务】
python app.py
# 访问 http://localhost:5000/api/health

【Docker运行】
docker-compose up -d

【测试和演示】
python test_demo.py

════════════════════════════════════════════════════════════════════════════════

📊 模型对比

模型      大小    速度      准确度    推荐场景
─────────────────────────────────────────────────
tiny    40MB    最快      低      快速测试
base    140MB   快        中      ⭐ 推荐
small   480MB   中等      较好    质量优先
medium  1.5GB   慢        好      长视频
large   2.9GB   最慢      最好    重要视频

════════════════════════════════════════════════════════════════════════════════

🔧 系统要求

✓ Python 3.8+
✓ FFmpeg        (音频提取)
✓ yt-dlp       (视频下载)
✓ Whisper      (语音识别)
✓ PyTorch      (深度学习)

检查安装：
pip list | grep -E "yt-dlp|whisper|torch"

════════════════════════════════════════════════════════════════════════════════

⚙️  常用参数

--model     whisper模型 (tiny/base/small/medium/large)
--api-key   OpenAI API密钥，用于更好的总结
--output-dir 自定义输出目录

示例：
python bili_whisper.py "URL" --model small --output-dir ./my_results

════════════════════════════════════════════════════════════════════════════════

📂 输出文件位置

下载的视频    → outputs/downloads/
提取的音频    → outputs/downloads/
转录文本      → outputs/transcripts/
最终摘要      → outputs/summaries/

【结果格式】
{
  "title": "视频标题",
  "url": "https://...",
  "timestamp": "2024-01-01T12:00:00",
  "transcript_length": 5000,
  "summary": "AI总结内容..."
}

════════════════════════════════════════════════════════════════════════════════

🌐 Web API 速查

【获取健康状态】
GET /api/health

【处理视频】
POST /api/process
{
  "url": "https://www.bilibili.com/video/...",
  "model": "base",
  "api_key": "sk-xxx"
}

【获取模型列表】
GET /api/models

【总结文本】
POST /api/summarize
{
  "text": "长文本...",
  "api_key": "sk-xxx"
}

【测试API】
curl http://localhost:5000/api/health
curl -X POST http://localhost:5000/api/process \\
  -H "Content-Type: application/json" \\
  -d '{"url":"https://www.bilibili.com/video/BV..."}'

════════════════════════════════════════════════════════════════════════════════

🐛 故障排除

❌ 找不到ffmpeg
→ 安装FFmpeg (Windows: choco install ffmpeg)

❌ 找不到whisper
→ pip install openai-whisper

❌ 找不到yt-dlp
→ pip install --upgrade yt-dlp

❌ CUDA错误
→ 脚本会自动降级到CPU，或修改_has_cuda()返回False

❌ 视频下载失败
→ 检查网络连接，更新yt-dlp：pip install --upgrade yt-dlp

❌ 模型下载慢
→ 正常现象，首次~400MB-3GB，可自动重试

════════════════════════════════════════════════════════════════════════════════

💡 高级技巧

【批量处理（大量视频）】
python batch_process.py urls.txt --model small

【使用环境变量存储API密钥】
export OPENAI_API_KEY="sk-xxx..."
python bili_whisper.py "URL"

【自定义输出目录】
python bili_whisper.py "URL" --output-dir ./my_output

【Docker运行（避免装环境）】
docker build -t bili-whisper .
docker run -p 5000:5000 bili-whisper python app.py

【Python中使用库】
from bili_whisper import BiliWhisper
whisper = BiliWhisper()
result = whisper.process_video("URL")

════════════════════════════════════════════════════════════════════════════════

📚 文档位置

README.md             → 完整使用指南
API_DOCS.md           → Web API详细文档
PROJECT_STRUCTURE.md  → 项目结构说明
这个文件本身        → 快速参考

════════════════════════════════════════════════════════════════════════════════

⏱️  处理时间预估

10分钟视频
├── Tiny模型   → 2-5分钟
├── Base模型   → 5-10分钟 ⭐
└── Small模型  → 10-20分钟

30分钟视频
├── Tiny模型   → 5-15分钟
├── Base模型   → 15-30分钟 ⭐
└── Small模型  → 30-60分钟

1小时视频
├── Tiny模型   → 10-30分钟
├── Base模型   → 30分钟-1小时 ⭐
└── Small模型  → 1-2小时

* 配有GPU可快10-50倍

════════════════════════════════════════════════════════════════════════════════

🔑 环境变量

OPENAI_API_KEY    OpenAI API密钥（可选）
WHISPER_MODEL     默认模型（默认: base）
OUTPUT_DIR        输出目录（默认: outputs）
FLASK_HOST        Web服务器地址（默认: 0.0.0.0）
FLASK_PORT        Web服务器端口（默认: 5000）

════════════════════════════════════════════════════════════════════════════════

✨ 获取帮助

python bili_whisper.py --help          查看命令行帮助
python batch_process.py --help         查看批量处理帮助
python quickstart.py                   初始化环境
python test_demo.py                    运行演示

════════════════════════════════════════════════════════════════════════════════

版本: 1.0.0
最后更新: 2024年
"""

if __name__ == "__main__":
    print(QUICK_REFERENCE)
