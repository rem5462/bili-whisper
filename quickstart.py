#!/usr/bin/env python3
"""
快速入门脚本 - 首次运行
"""

import os
import sys
import subprocess
from pathlib import Path


def check_python():
    """检查Python版本"""
    version = sys.version_info
    if version.major < 3 or version.minor < 8:
        print("❌ Python版本过低，需要3.8+")
        return False
    print(f"✓ Python版本: {version.major}.{version.minor}.{version.micro}")
    return True


def check_ffmpeg():
    """检查FFmpeg"""
    try:
        subprocess.run(["ffmpeg", "-version"], capture_output=True, check=True)
        print("✓ FFmpeg已安装")
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        print("❌ FFmpeg未安装")
        print("   请根据系统安装:")
        print("   - Windows: choco install ffmpeg 或 scoop install ffmpeg")
        print("   - macOS: brew install ffmpeg")
        print("   - Linux: sudo apt-get install ffmpeg")
        return False


def check_torch():
    """检查torch（GPU支持可选）"""
    try:
        import torch
        cuda_available = torch.cuda.is_available()
        print(f"✓ PyTorch已安装")
        if cuda_available:
            print(f"  GPU: {torch.cuda.get_device_name(0)}")
        else:
            print("  GPU: 未检测到CUDA")
        return True
    except ImportError:
        return False


def install_dependencies():
    """安装Python依赖"""
    print("\n正在安装依赖...")
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], check=True)
    print("✓ 依赖安装完成")


def download_whisper_model(model: str = "base"):
    """预加载Whisper模型"""
    print(f"\n正在下载Whisper {model}模型...")
    subprocess.run(
        [sys.executable, "-c", f"import whisper; whisper.load_model('{model}')"],
        check=True
    )
    print("✓ 模型下载完成")


def create_sample_config():
    """创建示例配置"""
    if not Path(".env").exists() and Path(".env.example").exists():
        import shutil
        shutil.copy(".env.example", ".env")
        print("✓ 已创建 .env 配置文件（请修改API密钥）")


def main():
    """主入口"""
    print("="*60)
    print("🚀 Bili Whisper 快速入门")
    print("="*60)

    # 检查环境
    print("\n【环境检查】")
    if not check_python():
        sys.exit(1)

    if not check_ffmpeg():
        sys.exit(1)

    check_torch()

    # 安装依赖
    print("\n【安装依赖】")
    if Path("requirements.txt").exists():
        install_dependencies()
    else:
        print("❌ 找不到 requirements.txt")
        sys.exit(1)

    # 下载模型
    print("\n【预加载Whisper模型】")
    try:
        download_whisper_model("base")
    except Exception as e:
        print(f"⚠️  模型下载失败: {e}")
        print("   不用担心，首次运行时会自动下载")

    # 创建配置
    create_sample_config()

    # 完成
    print("\n" + "="*60)
    print("✓ 安装完成！")
    print("="*60)
    print("\n快速开始:")
    print("  python bili_whisper.py 'https://www.bilibili.com/video/BV...'")
    print("\n更多信息:")
    print("  python bili_whisper.py --help")
    print("  cat README.md")
    print("="*60)


if __name__ == "__main__":
    main()
