FROM python:3.11-slim

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    ffmpeg \
    git \
    && rm -rf /var/lib/apt/lists/*

# 设置工作目录
WORKDIR /app

# 复制项目文件
COPY requirements.txt .
COPY bili_whisper.py .
COPY app.py .
COPY batch_process.py .

# 安装Python依赖
RUN pip install --no-cache-dir -r requirements.txt

# 下载Whisper base模型（可选，加快首次运行）
# RUN python -c "import whisper; whisper.load_model('base')"

# 创建输出目录
RUN mkdir -p outputs/downloads outputs/transcripts outputs/summaries

# 暴露Web API端口
EXPOSE 5000

# 默认命令
CMD ["python", "bili_whisper.py", "--help"]
