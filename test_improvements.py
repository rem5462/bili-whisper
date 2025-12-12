#!/usr/bin/env python3
"""测试改进后的视频下载和转录功能"""

import os
import sys
from pathlib import Path
from bili_whisper import BiliWhisper

def test_download_and_transcribe():
    """测试下载和转录功能"""
    print("\n" + "="*60)
    print("🧪 Bili Whisper 改进功能测试")
    print("="*60)

    # 初始化
    whisper = BiliWhisper("outputs")

    # 测试视频链接（请用实际的B站链接）
    test_url = "https://www.bilibili.com/video/BV1t4mJBpERV/?spm_id_from=333.999.0.0"

    print(f"\n1️⃣  测试下载（仅音频或最低画质）...")
    print(f"   链接: {test_url}")

    try:
        video_path, title = whisper.download_video(test_url)
        print(f"   ✅ 下载成功: {Path(video_path).name}")
        print(f"   文件大小: {Path(video_path).stat().st_size / 1024 / 1024:.2f} MB")

        print(f"\n2️⃣  测试音频提取...")
        audio_path = whisper.extract_audio(video_path, title)
        print(f"   ✅ 提取成功: {Path(audio_path).name}")
        print(f"   文件大小: {Path(audio_path).stat().st_size / 1024 / 1024:.2f} MB")

        print(f"\n3️⃣  测试语音识别（使用tiny模型快速测试）...")
        transcript = whisper.transcribe_audio(audio_path, title, model="tiny")
        print(f"   ✅ 转录成功")
        print(f"   转录长度: {len(transcript)} 字符")
        print(f"   转录预览: {transcript[:100]}...")

        print(f"\n4️⃣  检查缓存清理...")
        cache_files = list(Path("outputs/downloads").glob("*.*"))
        if len(cache_files) == 0:
            print(f"   ✅ 缓存已清理，无临时文件")
        else:
            print(f"   ⚠️  缓存中还有 {len(cache_files)} 个文件:")
            for f in cache_files:
                print(f"      - {f.name}")

        print(f"\n" + "="*60)
        print(f"✅ 所有测试通过！")
        print(f"="*60)

    except Exception as e:
        print(f"\n❌ 测试失败: {e}")
        return False

    return True

if __name__ == "__main__":
    success = test_download_and_transcribe()
    sys.exit(0 if success else 1)
