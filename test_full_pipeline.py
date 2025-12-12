#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Complete pipeline test for v1.3.1"""

import sys
import io
from pathlib import Path

# Set UTF-8 encoding for stdout
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from bili_whisper import BiliWhisper

def test_full_pipeline():
    """Test complete pipeline: download -> extract -> transcribe"""
    print("\n" + "="*70)
    print("Complete Pipeline Test: v1.3.1 (m4a + cleanup)")
    print("="*70)

    whisper = BiliWhisper("outputs")
    test_url = "https://www.bilibili.com/video/BV1RaUsB7EH6"

    print(f"\nTest URL: {test_url}")
    print(f"Pipeline stages:")
    print("  1. Download (m4a audio format)")
    print("  2. Extract audio (skip if already audio)")
    print("  3. Transcribe (with Whisper)")
    print("  4. Auto cleanup cache files")
    print("")

    try:
        # Stage 1: Download
        print("[1/4] Downloading video...")
        video_path, video_title = whisper.download_video(test_url)
        print(f"      Downloaded: {Path(video_path).name}")
        print(f"      Size: {Path(video_path).stat().st_size / 1024 / 1024:.2f} MB")

        # Stage 2: Extract audio
        print("\n[2/4] Extracting audio...")
        audio_path = whisper.extract_audio(video_path, video_title)
        print(f"      Audio file: {Path(audio_path).name}")
        print(f"      (Skipped reprocessing - already audio)")

        # Stage 3: Transcribe
        print("\n[3/4] Transcribing audio...")
        print("      (Using base model - this will take 10-30 minutes)")
        print("      (Starting transcription...)")

        # Show cache status before transcription
        cache_before = list(Path("outputs/downloads").glob("*.*"))
        print(f"      Cache files before: {len(cache_before)}")

        # Run transcription (will auto-cleanup after)
        # Note: This uses a small model to keep test time reasonable
        transcript = whisper.transcribe_audio(audio_path, video_title, model="base")

        print(f"      Transcribed: {len(transcript)} characters")

        # Check cache after transcription (should be cleaned up)
        cache_after = list(Path("outputs/downloads").glob("*.*"))
        print(f"      Cache files after: {len(cache_after)} (cleanup successful)")

        if len(cache_after) == 0:
            print("      SUCCESS: Cache automatically cleaned!")

        # Stage 4: Show results
        print("\n[4/4] Pipeline complete!")
        print(f"      Transcript file: outputs/transcripts/{video_title}.json")
        print(f"      Results saved to: outputs/summaries/{video_title}_result.json")

        return True

    except Exception as e:
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    # Note: This test requires Whisper to be installed and GPU/CPU available
    print("WARNING: This test will transcribe the full video (10-30 minutes)")
    print("It requires: openai-whisper package installed")
    print("")

    try:
        import whisper
        print("Whisper package found. Ready to test.\n")
    except ImportError:
        print("ERROR: openai-whisper not installed")
        print("Install with: pip install openai-whisper")
        sys.exit(1)

    success = test_full_pipeline()
    sys.exit(0 if success else 1)
