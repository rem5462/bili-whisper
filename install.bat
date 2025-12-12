@echo off
REM 快速安装脚本 - Windows批处理版

setlocal enabledelayedexpansion

echo ==================================
echo 🚀 Bili Whisper - Windows快速安装
echo ==================================

REM 检查Python
echo.
echo ✓ 检查Python...
python --version > nul 2>&1
if errorlevel 1 (
    echo ✗ 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)
for /f "tokens=2" %%i in ('python --version 2^>^&1') do set python_version=%%i
echo   Python版本: %python_version%

REM 检查pip
echo ✓ 检查pip...
pip --version > nul 2>&1
if errorlevel 1 (
    echo ✗ 未找到pip
    pause
    exit /b 1
)
echo   pip已安装

REM 安装依赖
echo.
echo ✓ 安装Python依赖...
python -m pip install --upgrade pip
pip install -r requirements.txt
if errorlevel 1 (
    echo ✗ 依赖安装失败
    pause
    exit /b 1
)
echo   ✓ 依赖安装完成

REM 检查FFmpeg
echo.
echo ✓ 检查FFmpeg...
where ffmpeg > nul 2>&1
if errorlevel 1 (
    echo   ⚠️  FFmpeg未安装，请手动安装:
    echo   - 使用Chocolatey: choco install ffmpeg
    echo   - 使用Scoop: scoop install ffmpeg
    echo   - 下载: https://ffmpeg.org/download.html
) else (
    echo   ✓ FFmpeg已安装
)

REM 创建输出目录
echo.
echo ✓ 创建输出目录...
if not exist "outputs\downloads" mkdir outputs\downloads
if not exist "outputs\transcripts" mkdir outputs\transcripts
if not exist "outputs\summaries" mkdir outputs\summaries
echo   ✓ 目录已创建

REM 验证安装
echo.
echo ✓ 验证安装...
python -c "import yt_dlp; import whisper; import torch; print('  ✓ 所有依赖库已安装')" || (
    echo   ✗ 某些依赖库缺失
    pause
    exit /b 1
)

echo.
echo ==================================
echo ✓ 安装完成！
echo ==================================
echo.
echo 快速开始:
echo   python bili_whisper.py "https://www.bilibili.com/video/BV..."
echo.
echo 查看帮助:
echo   python bili_whisper.py --help
echo   python QUICK_REFERENCE.py
echo.
echo ==================================

pause
