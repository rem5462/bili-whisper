# 修复B站视频下载
import fileinput
import sys

found = False
for line in fileinput.input('bili_whisper.py', inplace=True):
    if '-R", "5",' in line and found == False:
        print(line.rstrip())
        found = True
        # 添加B站特定参数
        print('            "--extractor-args", "bilibili:formats=best",  # B站格式选择')
    else:
        print(line.rstrip())

print("✓ bili_whisper.py已更新B站特定参数", file=sys.stderr)
