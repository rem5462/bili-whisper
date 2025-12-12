# B站视频快速总结工具 (Bili Whisper)

一个使用OpenAI Whisper进行语音识别，并通过LLM进行内容总结的B站视频处理工具。

## 功能特性

- 🎥 **自动下载** B站视频
- 🎵 **智能提取** 视频音频
- 🗣️ **语音识别** 使用Whisper进行中文语音转文字
- 🤖 **AI总结** 使用OpenAI API生成高质量摘要（可选）
- 📊 **结构化输出** JSON格式保存转录和总结结果
- 🚀 **GPU加速** 支持CUDA加速处理

## 系统要求

### 必需的系统工具

1. **Python 3.8+**
   ```bash
   python --version
   ```

2. **FFmpeg** - 用于音频提取
   ```bash
   # Windows (使用 Chocolatey)
   choco install ffmpeg

   # Windows (使用 Scoop)
   scoop install ffmpeg

   # macOS
   brew install ffmpeg

   # Linux (Ubuntu/Debian)
   sudo apt-get install ffmpeg
   ```

3. **yt-dlp** - 用于下载B站视频
   ```bash
   pip install yt-dlp
   ```

## 安装步骤

1. **克隆或下载项目**
   ```bash
   cd bili-whisper
   ```

2. **安装Python依赖**
   ```bash
   pip install -r requirements.txt
   ```

3. **验证安装**
   ```bash
   python bili_whisper.py --help
   ```

## 使用方法

### 基础用法

```bash
# 使用base模型（推荐，平衡速度和准确性）
python bili_whisper.py "https://www.bilibili.com/video/BV1xx411c7mD"

# 使用更小的tiny模型（更快但准确度较低）
python bili_whisper.py "https://www.bilibili.com/video/BV1xx411c7mD" --model tiny

# 使用更大的small或medium模型（更准确但速度较慢）
python bili_whisper.py "https://www.bilibili.com/video/BV1xx411c7mD" --model small
```

### 高级用法

```bash
# 使用OpenAI API进行更好的总结（需要API密钥）
python bili_whisper.py "https://www.bilibili.com/video/BV1xx411c7mD" \
  --api-key sk-xxx... \
  --model small

# 指定自定义输出目录
python bili_whisper.py "https://www.bilibili.com/video/BV1xx411c7mD" \
  --output-dir ./my_outputs
```

### 使用环境变量存储OpenAI API密钥

避免在命令行中暴露API密钥：

```bash
# Linux/macOS
export OPENAI_API_KEY="sk-xxx..."

# Windows (cmd)
set OPENAI_API_KEY=sk-xxx...

# Windows (PowerShell)
$env:OPENAI_API_KEY="sk-xxx..."

# 然后直接运行命令（会自动使用环境变量）
python bili_whisper.py "https://www.bilibili.com/video/BV1xx411c7mD"
```

或创建 `.env` 文件：

```bash
# .env
OPENAI_API_KEY=sk-xxx...
```

然后：
```bash
# 需要安装 python-dotenv
pip install python-dotenv

# 修改代码来加载.env文件（见下面的扩展用法）
```

## Whisper模型选择

| 模型 | 性能 | 速度 | 内存占用 | 建议场景 |
|------|------|------|---------|----------|
| tiny | 低 | 很快 | 少 | 快速测试 |
| base | 中 | 快 | 中 | **推荐** |
| small | 较好 | 中等 | 较多 | 质量要求高 |
| medium | 好 | 慢 | 多 | 重要视频 |
| large | 最好 | 很慢 | 最多 | 最高准确度 |

## 输出结构

```
outputs/
├── downloads/          # 下载的视频和音频
│   ├── 视频标题.mp4
│   └── 视频标题_audio.mp3
├── transcripts/        # 转录结果
│   └── 视频标题.json
└── summaries/          # 最终结果
    └── 视频标题_result.json
```

### 结果示例

```json
{
  "title": "视频标题",
  "url": "https://www.bilibili.com/video/...",
  "timestamp": "2024-01-01T12:00:00",
  "transcript_length": 5000,
  "summary_length": 200,
  "transcript": "视频转录的前500个字...",
  "summary": "AI生成的完整摘要..."
}
```

## 故障排除

### 1. 找不到FFmpeg
```bash
# Windows: 验证FFmpeg是否在PATH中
where ffmpeg

# macOS/Linux:
which ffmpeg

# 如果未安装，参考上面的系统要求部分
```

### 2. Whisper模型下载缓慢
```bash
# 首次运行时Whisper会下载模型（~400MB~3GB）
# 可以手动预加载：
python -c "import whisper; whisper.load_model('base')"
```

### 3. CUDA/GPU错误
```bash
# 如果遇到GPU错误，脚本会自动回退到CPU
# 或者手动强制使用CPU：
# 修改 _has_cuda() 方法返回False
```

### 4. 视频下载失败
```bash
# 更新yt-dlp
pip install --upgrade yt-dlp

# 尝试使用代理（如果在中国）
# 在bash命令中添加代理设置
```

## 高级扩展

### 加载.env文件

修改脚本顶部添加：
```python
from dotenv import load_dotenv
load_dotenv()
```

### 批量处理多个视频

创建 `batch_process.py`：
```python
from bili_whisper import BiliWhisper

urls = [
    "https://www.bilibili.com/video/BV1xx411c7mD",
    "https://www.bilibili.com/video/BV2xx411c7mD",
]

whisper = BiliWhisper()
for url in urls:
    try:
        result = whisper.process_video(url, model="base")
        print(f"✓ {result['title']}")
    except Exception as e:
        print(f"✗ 失败: {e}")
```

### 自定义总结策略

修改 `_summarize_local()` 方法使用更复杂的算法，或集成其他LLM服务（如Claude、本地LLM等）。

## API集成示例

### 使用Claude API进行总结

```python
import anthropic

def summarize_with_claude(text: str, api_key: str) -> str:
    client = anthropic.Anthropic(api_key=api_key)
    message = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=1024,
        messages=[
            {
                "role": "user",
                "content": f"请用中文总结以下视频内容，突出关键信息:\n\n{text[:3000]}"
            }
        ]
    )
    return message.content[0].text
```

## 性能建议

1. **首次运行**: 预留充足时间用于下载Whisper模型
2. **GPU**: 如有NVIDIA GPU，确保CUDA正确安装以获得10-50倍的加速
3. **模型选择**: 对于长视频（>30分钟），优先使用base或tiny模型
4. **并行处理**: 对于批量任务，可以在后台启动多个进程

## 许可证

MIT

## 常见问题

**Q: 支持其他视频网站吗？**
A: 可以！yt-dlp支持数百个视频网站，只需更改URL

**Q: 如何处理多语言视频？**
A: 修改 `transcribe_audio()` 中的 `--language zh` 参数，或删除该参数让Whisper自动检测

**Q: 转录文本可以编辑吗？**
A: 可以！修改 `outputs/transcripts/` 中的JSON文件后重新运行总结步骤

**Q: 如何提高准确度？**
A: 使用更大的模型（small/medium/large）或使用OpenAI API的付费模型

---

如有问题，请提出Issue或查看官方文档：
- [Whisper GitHub](https://github.com/openai/whisper)
- [yt-dlp GitHub](https://github.com/yt-dlp/yt-dlp)
- [FFmpeg官网](https://ffmpeg.org/)
