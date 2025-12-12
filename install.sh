#!/bin/bash
# 快速安装脚本 - 一键搭建环境

set -e

echo "=================================="
echo "🚀 Bili Whisper 快速安装"
echo "=================================="

# 检查Python
echo ""
echo "✓ 检查Python..."
python_version=$(python --version 2>&1 | awk '{print $2}')
echo "  Python版本: $python_version"

# 检查pip
echo "✓ 检查pip..."
pip_version=$(pip --version | awk '{print $2}')
echo "  pip版本: $pip_version"

# 安装依赖
echo ""
echo "✓ 安装Python依赖..."
pip install --upgrade pip
pip install -r requirements.txt
echo "  ✓ 依赖安装完成"

# 检查FFmpeg
echo ""
echo "✓ 检查FFmpeg..."
if command -v ffmpeg &> /dev/null; then
    ffmpeg_version=$(ffmpeg -version | head -n 1)
    echo "  ✓ FFmpeg已安装"
    echo "  $ffmpeg_version"
else
    echo "  ⚠️  FFmpeg未安装，请手动安装:"
    echo "     - Windows: choco install ffmpeg 或 scoop install ffmpeg"
    echo "     - macOS: brew install ffmpeg"
    echo "     - Linux: sudo apt-get install ffmpeg"
fi

# 下载Whisper模型
echo ""
echo "✓ 下载Whisper base模型..."
python -c "import whisper; whisper.load_model('base')" && echo "  ✓ 模型下载完成" || echo "  ⚠️  模型下载失败，首次运行时会自动下载"

# 创建输出目录
echo ""
echo "✓ 创建输出目录..."
mkdir -p outputs/{downloads,transcripts,summaries}
echo "  ✓ 目录已创建"

# 验证安装
echo ""
echo "✓ 验证安装..."
python -c "
import sys
try:
    import yt_dlp
    import whisper
    import torch
    import requests
    print('  ✓ 所有依赖库已安装')
except ImportError as e:
    print(f'  ✗ 缺少依赖: {e}')
    sys.exit(1)
"

echo ""
echo "=================================="
echo "✓ 安装完成！"
echo "=================================="
echo ""
echo "快速开始:"
echo "  python bili_whisper.py 'https://www.bilibili.com/video/BV...'"
echo ""
echo "查看帮助:"
echo "  python bili_whisper.py --help"
echo "  python QUICK_REFERENCE.py"
echo ""
echo "=================================="
