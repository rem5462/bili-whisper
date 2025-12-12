# 项目结构说明

```
bili-whisper/
├── bili_whisper.py          # 核心库 - BiliWhisper类的实现
├── app.py                   # Flask Web API服务器
├── batch_process.py         # 批量处理脚本
├── quickstart.py            # 快速入门和环境检查脚本
├── test_demo.py             # 测试和演示脚本
│
├── requirements.txt         # Python依赖列表
├── .env.example            # 环境变量示例
├── .gitignore              # Git忽略文件
│
├── Dockerfile              # Docker容器配置
├── docker-compose.yml      # Docker Compose配置
│
├── README.md               # 项目说明和使用指南
├── API_DOCS.md             # Web API详细文档
├── urls_example.txt        # 批处理URL示例
│
└── outputs/                # 输出目录（自动创建）
    ├── downloads/          # 下载的视频和音频
    ├── transcripts/        # Whisper转录结果
    └── summaries/          # 最终总结结果
```

## 文件说明

### 核心文件

#### `bili_whisper.py`
- **主要类**: `BiliWhisper`
- **功能**:
  - 下载B站视频 (`download_video`)
  - 提取音频 (`extract_audio`)
  - 语音转文字 (`transcribe_audio`)
  - 文本总结 (`summarize_text`)
  - 完整流程处理 (`process_video`)
- **用途**: 命令行工具和库使用

#### `app.py`
- **框架**: Flask Web框架
- **功能**:
  - `/api/health` - 健康检查
  - `/api/process` - 处理B站视频
  - `/api/summarize` - 总结文本
  - `/api/models` - 获取模型列表
- **用途**: Web API服务器，支持HTTP请求

#### `batch_process.py`
- **主要类**: `BatchProcessor`
- **功能**:
  - 从文件读取URL列表
  - 批量处理多个视频
  - 生成处理报告
- **用途**: 批量处理多个视频

#### `quickstart.py`
- **功能**:
  - 检查Python版本
  - 检查FFmpeg安装
  - 安装依赖
  - 预加载Whisper模型
- **用途**: 首次运行时的环境配置

#### `test_demo.py`
- **功能**:
  - 测试依赖库
  - 演示本地总结
  - 显示模型信息
  - 显示使用示例
- **用途**: 学习和测试

### 配置文件

#### `requirements.txt`
核心依赖包：
- `yt-dlp` - B站视频下载
- `openai-whisper` - 语音识别
- `torch` / `torchaudio` - 深度学习框架
- `requests` - HTTP请求库
- `click` - 命令行工具
- `python-dotenv` - 环境变量加载
- `flask` - Web框架（app.py使用）

#### `.env.example`
环境变量模板：
```
OPENAI_API_KEY=sk-xxx
WHISPER_MODEL=base
OUTPUT_DIR=outputs
FLASK_HOST=0.0.0.0
FLASK_PORT=5000
```

#### `Dockerfile`
Docker镜像配置，包含：
- Python 3.11基础镜像
- FFmpeg和Git系统依赖
- Python包依赖安装
- 输出目录创建

#### `docker-compose.yml`
简化Docker部署：
- 定义容器构建和运行
- 端口映射 (5000)
- 卷挂载 (输出目录)
- 环境变量传递

### 文档

#### `README.md`
完整的使用指南：
- 功能特性
- 系统要求
- 安装步骤
- 使用方法
- 模型选择
- 故障排除
- 高级扩展

#### `API_DOCS.md`
Web API接口文档：
- API端点说明
- 请求/响应格式
- 使用示例
- 错误处理
- 部署指南

### 示例文件

#### `urls_example.txt`
批处理的URL示例文件，格式为每行一个URL

---

## 使用场景

### 场景1：单个视频处理（命令行）
```bash
python bili_whisper.py "https://www.bilibili.com/video/BV..."
```
- 使用: `bili_whisper.py`
- 输出: JSON文件到 `outputs/summaries/`

### 场景2：批量处理多个视频
```bash
python batch_process.py urls.txt
```
- 使用: `batch_process.py`
- 输入: `urls_example.txt` 格式的文件
- 输出: `batch_report.json`

### 场景3：Web API服务
```bash
python app.py
# 访问 http://localhost:5000/api/...
```
- 使用: `app.py`
- 方式: HTTP POST请求
- 输出: JSON响应

### 场景4：Docker部署
```bash
docker-compose up -d
```
- 使用: `Dockerfile` + `docker-compose.yml`
- 方式: 容器化部署
- 输出: 挂载到本地 `outputs/` 目录

### 场景5：作为Python库
```python
from bili_whisper import BiliWhisper

whisper = BiliWhisper()
result = whisper.process_video(url)
```
- 使用: `bili_whisper.py` 中的 `BiliWhisper` 类
- 方式: Python脚本中导入使用

---

## 处理流程

### 标准处理流程

1. **下载视频** (`download_video`)
   - 使用 yt-dlp 下载B站视频
   - 保存到 `outputs/downloads/`

2. **提取音频** (`extract_audio`)
   - 使用 FFmpeg 从视频提取音频
   - 保存为 MP3 格式

3. **语音识别** (`transcribe_audio`)
   - 使用 OpenAI Whisper 进行转录
   - 支持中文识别
   - 保存为 JSON 格式

4. **文本总结** (`summarize_text`)
   - 本地方法：提取关键句子
   - 或使用 OpenAI API 进行智能总结

5. **保存结果**
   - JSON 格式保存到 `outputs/summaries/`
   - 包含完整的转录和摘要

### 时间估算

| 视频长度 | Tiny模型 | Base模型 | Small模型 |
|---------|---------|---------|----------|
| 10分钟  | 2-5分钟 | 5-10分钟 | 10-20分钟 |
| 30分钟  | 5-15分钟 | 15-30分钟 | 30-60分钟 |
| 1小时   | 10-30分钟 | 30分钟-1小时 | 1-2小时 |

*注: 实际时间受GPU、网络速度等因素影响*

---

## 常见操作

### 安装和设置
```bash
python quickstart.py      # 一键安装
```

### 处理单个视频
```bash
python bili_whisper.py "URL"                    # 使用base模型
python bili_whisper.py "URL" --model small      # 使用small模型
python bili_whisper.py "URL" --api-key sk-xxx   # 使用OpenAI总结
```

### 批量处理
```bash
python batch_process.py urls.txt                # 处理URL文件
python batch_process.py urls.txt --model small  # 指定模型
```

### 启动Web服务
```bash
python app.py                                    # 开发模式
gunicorn -w 4 app:app                           # 生产模式
```

### Docker运行
```bash
docker-compose up -d                            # 启动容器
docker-compose logs -f                          # 查看日志
docker-compose down                             # 停止容器
```

### 测试和演示
```bash
python test_demo.py                             # 运行演示
```

---

## 扩展和定制

### 修改总结算法
编辑 `bili_whisper.py` 的 `_summarize_local()` 方法

### 支持其他视频网站
修改 `download_video()` 方法中的 yt-dlp 参数

### 集成其他LLM
修改 `summarize_text()` 方法，添加新的API调用

### 添加数据库存储
修改 `process_video()` 方法，保存结果到数据库

### 实现异步处理
集成 Celery + Redis 处理Web API的异步任务

---

## 目录权限

确保以下目录可写：
```bash
mkdir -p outputs/{downloads,transcripts,summaries}
chmod 755 outputs
```

---

## 日志配置

脚本使用 Python 的 `logging` 模块，日志级别为 `INFO`。
可以修改 `bili_whisper.py` 的日志级别：

```python
logging.basicConfig(level=logging.DEBUG)  # 更详细的日志
```

---

版本: 1.0.0
更新: 2024-01-01
