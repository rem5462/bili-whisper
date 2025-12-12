#!/usr/bin/env python3
"""
测试和演示脚本
"""

import sys
from pathlib import Path
from bili_whisper import BiliWhisper


def demo_local_summarization():
    """演示本地总结功能"""
    print("\n" + "="*60)
    print("【演示】本地文本总结")
    print("="*60)

    sample_text = """
    今天我学习了Python编程的基础知识。首先，我了解了变量和数据类型，
    包括整数、浮点数、字符串等。其次，我学习了如何使用条件语句（if-else）
    来控制程序流程。最后，我练习了编写简单的循环结构（for和while）。
    通过这些学习，我掌握了Python的基本语法，可以开始编写简单的程序了。
    """

    whisper = BiliWhisper()
    summary = whisper.summarize_text(sample_text)

    print(f"\n原文 ({len(sample_text)} 字):")
    print(sample_text)
    print(f"\n摘要 ({len(summary)} 字):")
    print(summary)


def test_dependencies():
    """测试依赖"""
    print("\n" + "="*60)
    print("【检查】依赖库")
    print("="*60)

    dependencies = {
        "yt_dlp": "视频下载",
        "whisper": "语音识别",
        "torch": "深度学习框架（可选）",
        "requests": "HTTP请求",
        "click": "命令行工具"
    }

    for lib, description in dependencies.items():
        try:
            __import__(lib)
            print(f"✓ {lib:15} - {description}")
        except ImportError:
            print(f"✗ {lib:15} - {description} (未安装)")


def test_video_download():
    """测试视频下载（需要真实URL）"""
    print("\n" + "="*60)
    print("【测试】视频下载功能")
    print("="*60)

    test_url = "https://www.bilibili.com/video/BV1xx411c7mD"

    print(f"\n测试URL: {test_url}")
    print("⚠️  实际下载请提供真实的B站视频链接")
    print("   python bili_whisper.py 'https://www.bilibili.com/video/BV...'")


def test_model_selection():
    """模型选择指南"""
    print("\n" + "="*60)
    print("【指南】Whisper模型选择")
    print("="*60)

    models = [
        ("tiny", "~40MB", "很快 (10-20s)", "低", "快速测试"),
        ("base", "~140MB", "快 (30-60s)", "中", "推荐使用"),
        ("small", "~480MB", "中等 (1-2m)", "较好", "质量优先"),
        ("medium", "~1.5GB", "慢 (5-10m)", "好", "重要视频"),
        ("large", "~2.9GB", "很慢 (15-30m)", "最好", "最高准确度"),
    ]

    print(f"\n{'模型':<10} {'大小':<15} {'速度':<20} {'准确度':<10} {'场景':<15}")
    print("-" * 75)
    for model, size, speed, accuracy, use_case in models:
        print(f"{model:<10} {size:<15} {speed:<20} {accuracy:<10} {use_case:<15}")


def show_usage_examples():
    """使用示例"""
    print("\n" + "="*60)
    print("【示例】常见用法")
    print("="*60)

    examples = [
        ("基础用法", "python bili_whisper.py 'https://www.bilibili.com/video/BV...'"),
        ("使用small模型", "python bili_whisper.py 'https://www.bilibili.com/video/BV...' --model small"),
        ("使用OpenAI总结", "python bili_whisper.py 'https://www.bilibili.com/video/BV...' --api-key sk-xxx"),
        ("自定义输出目录", "python bili_whisper.py 'https://www.bilibili.com/video/BV...' --output-dir ./my_outputs"),
        ("批量处理", "python batch_process.py urls.txt --model small"),
        ("启动Web API", "python app.py  # 访问 http://localhost:5000"),
    ]

    print()
    for desc, cmd in examples:
        print(f"• {desc}:")
        print(f"  {cmd}\n")


def main():
    """主入口"""
    print("\n" + "="*60)
    print("🎬 Bili Whisper - 测试和演示")
    print("="*60)

    # 测试依赖
    test_dependencies()

    # 显示模型选择
    test_model_selection()

    # 显示使用示例
    show_usage_examples()

    # 演示本地总结
    demo_local_summarization()

    # 测试下载
    test_video_download()

    print("\n" + "="*60)
    print("✓ 演示完成！")
    print("="*60)
    print("\n后续步骤:")
    print("1. 确保安装了 FFmpeg")
    print("2. 运行: python bili_whisper.py 'B站视频URL'")
    print("3. 等待处理完成（取决于视频长度和选择的模型）")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
