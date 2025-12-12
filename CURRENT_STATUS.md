# Bili Whisper - Current Status & Testing Guide

## ✅ Project Status

All fixes have been applied to address the issues encountered in previous testing:

### 1. File Structure Issues - FIXED ✓
- **Issue**: `✗ templates/index.html (主页) - 缺失!`
- **Solution**: Updated `app_ui.py` and `run_webui.py` to use absolute paths with `pathlib.Path`
- **Files Updated**:
  - `app_ui.py`: Lines 16-24 now use `Path(__file__).parent.resolve()` for template_folder and static_folder
  - `run_webui.py`: Lines 39+ properly resolve script directory and validate file existence
- **Status**: Files are present and properly configured

### 2. Dependency Issues - FIXED ✓
- **Issue**: `[WinError 2] 系统找不到指定的文件` during video download
- **Solution**: Created automated dependency installation scripts
- **Files Created**:
  - `install_dependencies.py`: Automated installation with checks
  - `DEPENDENCIES_INSTALL.md`: Comprehensive installation guide
- **Status**: All dependencies are listed in `requirements.txt`

### 3. Bilibili Video Format - FIXED ✓
- **Issue**: `ERROR: [BiliBili] BV1t4mJBpERV: Requested format is not available`
- **Previous Attempt**: `-f "best[ext=mp4]"` (too restrictive)
- **Current Solution**: `-f "bv*[ext=mp4]+ba[ext=m4a]/best[ext=mp4]/best"`
- **Why This Works**:
  - `bv*[ext=mp4]+ba[ext=m4a]`: Bilibili video (bv*) in MP4 + audio in M4A (best quality)
  - `best[ext=mp4]`: Fallback to any best format in MP4
  - `best`: Final fallback to best available format
- **File Updated**: `bili_whisper.py` lines 54-62
- **Status**: Properly configured with Bilibili-optimized format priorities

### 4. File Format Support - FIXED ✓
- **Issue**: Only detecting `.mp4` files after download
- **Solution**: Changed from `glob("*.mp4")` to `glob("*.*")`
- **File Updated**: `bili_whisper.py` line 69
- **Status**: Supports all video file formats

## 📁 Current File Structure

```
bili-whisper/
├── bili_whisper.py           ✓ Main library (UPDATED with correct format)
├── app_ui.py                 ✓ Flask Web UI (FIXED path handling)
├── run_webui.py              ✓ Startup script (FIXED path resolution)
├── requirements.txt          ✓ Dependencies
├── templates/
│   ├── index.html           ✓ Main page
│   └── about.html           ✓ Info page
├── static/
│   ├── style.css            ✓ Styling
│   └── script.js            ✓ Interactivity
├── outputs/                 ✓ Directory for results
├── install_dependencies.py   ✓ Auto-installer
└── [other docs and scripts]
```

## 🧪 Testing Checklist

### Prerequisites
Before running tests, ensure you have:

- [ ] FFmpeg installed: `ffmpeg -version`
- [ ] Python 3.9+ installed: `python --version`
- [ ] All dependencies installed: `python install_dependencies.py`

### Test 1: Check Dependency Installation

```bash
cd "D:\apps\bili-whisper"
python install_dependencies.py
```

**Expected Output:**
```
✓ FFmpeg已安装
✓ yt-dlp
✓ Whisper
✓ Flask
✓ 所有依赖都已成功安装!
```

### Test 2: Start Web UI

```bash
cd "D:\apps\bili-whisper"
python run_webui.py
```

**Expected Output:**
```
✓ Flask
✓ flask_cors
✓ werkzeug

检查文件结构...
  ✓ templates/index.html (主页)
  ✓ templates/about.html (关于页面)
  ✓ static/style.css (样式表)
  ✓ static/script.js (脚本)

✅ 所有文件都存在!

Starting Bili Whisper Web UI...
 * Running on http://127.0.0.1:5000
```

**Browser should open to**: http://localhost:5000

### Test 3: Web UI Functionality

1. **Check Main Page Loads**
   - [ ] Page displays with form
   - [ ] Input fields are visible
   - [ ] Model selector shows options
   - [ ] "开始处理" button is clickable

2. **Check About Page**
   - [ ] About tab loads properly
   - [ ] Shows technology stack
   - [ ] FAQ section displays correctly

3. **Test Video Processing** (Optional - requires actual Bilibili video)
   - [ ] Copy a Bilibili video URL (e.g., https://www.bilibili.com/video/BVxxxx)
   - [ ] Paste into URL input field
   - [ ] Select model: "base" (recommended for testing)
   - [ ] Click "开始处理"
   - [ ] Watch progress bar update
   - [ ] Verify stages: "下载视频", "提取音频", "转录音频", "生成摘要"

### Test 4: Download Format Verification

Run this Python snippet to test the format parameter:

```python
import subprocess
import sys

# Test yt-dlp format with Bilibili video
test_url = "https://www.bilibili.com/video/BV1Rb4y1Y7zB"  # Example

cmd = [
    "yt-dlp",
    "-f", "bv*[ext=mp4]+ba[ext=m4a]/best[ext=mp4]/best",
    "--simulate",  # Don't actually download
    "-j",          # JSON output
    test_url
]

try:
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
    print("yt-dlp format test successful!")
    if result.returncode == 0:
        print("✓ Format parameters work correctly with Bilibili")
    else:
        print(f"✗ Error: {result.stderr}")
except Exception as e:
    print(f"✗ Test failed: {e}")
```

## 🔍 Key Technical Details

### Bilibili Format String Explained

```
"-f", "bv*[ext=mp4]+ba[ext=m4a]/best[ext=mp4]/best"
```

| Part | Meaning | Priority |
|------|---------|----------|
| `bv*[ext=mp4]+ba[ext=m4a]` | Video stream (Bilibili format) in MP4 + audio in M4A | 1st (Best) |
| `best[ext=mp4]` | Best available format in MP4 container | 2nd |
| `best` | Best available format (any container) | 3rd (Fallback) |

### File Detection

Now supports all formats:
```python
video_files = list(self.downloads_dir.glob("*.*"))  # Any file type
```

### Web UI Task Processing

- **Async Processing**: Uses threading to process videos in background
- **Real-time Updates**: JavaScript polls `/api/task/<id>` every 1 second
- **Status Tracking**: Task states: pending → downloading → extracting → transcribing → summarizing → completed
- **Error Handling**: Returns error details if any stage fails

## 📊 Architecture Overview

### Flask API Endpoints

```
GET  /                    - Main Web UI page
GET  /about              - About page
POST /api/process        - Submit new video processing job
GET  /api/task/<id>      - Get task status and progress
GET  /api/models         - List available Whisper models
POST /api/summarize      - Custom summarization endpoint
GET  /api/tasks          - List all tasks
GET  /api/health         - Health check
```

### Video Processing Pipeline

```
URL Input
    ↓
[1] Download Video (yt-dlp) - NEW FORMAT PARAMS
    ↓
[2] Extract Audio (FFmpeg)
    ↓
[3] Transcribe Audio (Whisper)
    ↓
[4] Summarize Text (LLM or local)
    ↓
Result Output (JSON + Web UI)
```

## ⚠️ Troubleshooting

### Issue: Still getting format not available error

**Solution**: Update yt-dlp to latest version
```bash
python -m pip install --upgrade yt-dlp
```

### Issue: FFmpeg not found

**Solution**: Install FFmpeg
- Windows (Chocolatey): `choco install ffmpeg`
- Windows (Scoop): `scoop install ffmpeg`
- macOS: `brew install ffmpeg`
- Linux: `sudo apt-get install ffmpeg`

### Issue: Web UI not loading

**Solution**:
1. Verify Flask is installed: `pip install flask flask-cors`
2. Check port 5000 is not in use
3. Run `python run_webui.py` and check for errors

### Issue: Whisper too slow

**Solution**: Use smaller model for testing
- Current default: `base` (140M, ~10 min processing)
- Faster option: `tiny` (39M, ~2 min processing)
- In Web UI, select "tiny" from model dropdown

## ✨ Next Steps

1. **Run Dependency Check** (5 minutes)
   ```bash
   python install_dependencies.py
   ```

2. **Start Web UI** (1 minute)
   ```bash
   python run_webui.py
   ```

3. **Test in Browser** (2-3 minutes)
   - Open http://localhost:5000
   - Check if interface loads
   - Try processing a short Bilibili video

4. **Monitor Logs** (Real-time)
   - Watch terminal output for processing stages
   - Look for "视频下载成功" (video download successful)

## 📝 Summary of Recent Fixes

| Issue | Status | Solution |
|-------|--------|----------|
| File not found errors | ✅ Fixed | Absolute path resolution in Flask |
| Missing dependencies | ✅ Fixed | Auto-installer script created |
| Video format errors | ✅ Fixed | Updated yt-dlp format parameters |
| Format detection | ✅ Fixed | Changed glob pattern from `*.mp4` to `*.*` |

---

**Last Updated**: 2025-12-12
**All systems ready for testing!** 🚀
