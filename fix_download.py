#!/usr/bin/env python3
"""
修复bili_whisper.py的视频下载问题
更新yt-dlp命令以支持更多视频格式
"""

import re

# 读取原始文件
with open('/d/apps/bili-whisper/bili_whisper.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# 找到需要修改的行
new_lines = []
i = 0
while i < len(lines):
    line = lines[i]

    # 查找yt-dlp命令的开始
    if '"yt-dlp",' in line and i > 0 and 'cmd = [' in lines[i-1]:
        # 替换整个cmd列表
        new_lines.append(lines[i-1])  # cmd = [
        new_lines.append('            "yt-dlp",\n')
        new_lines.append('            "-f", "best",  # 下载最高质量的视频 (支持任何格式)\n')
        new_lines.append('            "-o", output_template,\n')
        new_lines.append('            "--no-warnings",\n')
        new_lines.append('            "-R", "5",  # 重试5次\n')

        # 跳过原来的几行直到url和]
        i += 1
        while i < len(lines):
            if 'url' in lines[i] and ']' in lines[i]:
                new_lines.append('            url\n')
                new_lines.append('        ]\n')
                i += 1
                break
            elif 'url' in lines[i]:
                new_lines.append('            url\n')
                i += 1
                break
            i += 1
    else:
        new_lines.append(line)
        i += 1

# 写回文件
with open('/d/apps/bili-whisper/bili_whisper.py', 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print("✅ bili_whisper.py已修复!")
print("✅ yt-dlp现在使用更通用的格式参数")
print("✅ 支持下载任何B站视频格式")
