#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""测试视频下载功能"""

import sys
import io
from pathlib import Path

# Set UTF-8 encoding for stdout
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from bili_whisper import BiliWhisper

def test_download():
    """测试下载"""
    print("\n" + "="*60)
    print("Test: Video Download (v1.3.1 m4a format)")
    print("="*60)

    whisper = BiliWhisper("outputs")

    # 测试 URL - 使用之前出错的视频
    test_url = "https://www.bilibili.com/video/BV1RaUsB7EH6"

    print(f"\nDownloading: {test_url}")
    print("   (This may take a few minutes...)")
    print("   ")
    print("   Download strategy:")
    print("   1. Try downloading m4a audio format")
    print("   2. Fallback to lowest quality video")
    print("")

    try:
        video_path, title = whisper.download_video(test_url)

        print(f"\nSuccess!")
        print(f"   File path: {video_path}")

        # 检查文件信息
        file_path = Path(video_path)
        if file_path.exists():
            size_mb = file_path.stat().st_size / 1024 / 1024
            print(f"   File size: {size_mb:.2f} MB")
            print(f"   File format: {file_path.suffix}")
            print(f"   File exists: Yes")
            return True
        else:
            print(f"   File exists: No (ERROR)")
            return False

    except Exception as e:
        print(f"\nFailed: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = test_download()
    sys.exit(0 if success else 1)


