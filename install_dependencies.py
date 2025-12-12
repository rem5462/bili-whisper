#!/usr/bin/env python3
"""
一键安装所有依赖的脚本
自动检查和安装所需的系统和Python依赖
"""

import os
import sys
import subprocess
from pathlib import Path


def run_command(cmd, description="", show_output=False):
    """运行命令并返回结果"""
    try:
        if show_output:
            result = subprocess.run(cmd, shell=True, text=True)
            return result.returncode == 0
        else:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            if description and result.returncode == 0:
                print(f"  ✓ {description}")
            elif description and result.returncode != 0:
                print(f"  ✗ {description}")
            return result.returncode == 0
    except Exception as e:
        print(f"  ✗ 执行失败: {e}")
        return False


def check_ffmpeg():
    """检查FFmpeg"""
    print("\n检查FFmpeg...")
    result = subprocess.run("ffmpeg -version", shell=True, capture_output=True, text=True)
    if result.returncode == 0:
        print("  ✓ FFmpeg已安装")
        return True
    else:
        print("  ✗ FFmpeg未安装或不在PATH中")
        print("\n  安装说明:")
        print("  - Windows (Chocolatey): choco install ffmpeg")
        print("  - Windows (Scoop): scoop install ffmpeg")
        print("  - macOS: brew install ffmpeg")
        print("  - Linux: sudo apt-get install ffmpeg")
        return False


def check_python_packages():
    """检查Python包"""
    print("\n检查Python包...")

    required = ['flask', 'flask_cors', 'yt_dlp', 'whisper', 'torch']
    missing = []

    for pkg in required:
        try:
            __import__(pkg)
            print(f"  ✓ {pkg}")
        except ImportError:
            print(f"  ✗ {pkg}")
            missing.append(pkg)

    return missing


def install_python_packages():
    """安装Python包"""
    print("\n安装Python包...")

    # 更新pip
    print("  更新pip...")
    run_command(f"{sys.executable} -m pip install --upgrade pip", show_output=False)

    # 安装requirements.txt
    req_file = Path(__file__).parent / 'requirements.txt'
    if req_file.exists():
        print("  安装requirements.txt中的依赖...")
        run_command(f"{sys.executable} -m pip install -r {req_file}", show_output=True)
        return True
    else:
        print("  ✗ 未找到requirements.txt")
        return False


def verify_installation():
    """验证安装"""
    print("\n验证安装...")

    all_ok = True

    # 检查FFmpeg
    if run_command("ffmpeg -version", "FFmpeg"):
        pass
    else:
        all_ok = False

    # 检查yt-dlp
    if run_command(f"{sys.executable} -m yt_dlp --version", "yt-dlp"):
        pass
    else:
        all_ok = False

    # 检查Whisper
    if run_command(f"{sys.executable} -c \"import whisper\"", "Whisper"):
        pass
    else:
        all_ok = False

    # 检查Flask
    if run_command(f"{sys.executable} -c \"import flask\"", "Flask"):
        pass
    else:
        all_ok = False

    return all_ok


def main():
    """主函数"""
    print("""
    ╔════════════════════════════════════════════════════════╗
    ║                                                        ║
    ║         Bili Whisper 依赖一键安装脚本               ║
    ║                                                        ║
    ╚════════════════════════════════════════════════════════╝
    """)

    # 步骤1: 检查FFmpeg
    ffmpeg_ok = check_ffmpeg()

    if not ffmpeg_ok:
        print("\n⚠️  请先安装FFmpeg!")
        print("安装完成后再运行此脚本")
        sys.exit(1)

    # 步骤2: 检查Python包
    missing = check_python_packages()

    if missing:
        print(f"\n需要安装 {len(missing)} 个包: {', '.join(missing)}")
        input("\n按Enter开始安装...")

        # 步骤3: 安装依赖
        if install_python_packages():
            print("\n✓ 依赖安装完成!")
        else:
            print("\n✗ 安装过程中出现错误")
            sys.exit(1)
    else:
        print("\n✓ 所有Python包都已安装")

    # 步骤4: 验证
    if verify_installation():
        print("\n" + "="*60)
        print("✅ 所有依赖都已成功安装!")
        print("="*60)
        print("\n现在可以启动Web UI了:")
        print("  python run_webui.py")
    else:
        print("\n⚠️  某些依赖可能未正确安装")
        print("请检查上面的错误信息")
        sys.exit(1)


if __name__ == '__main__':
    main()
