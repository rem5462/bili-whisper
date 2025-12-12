# 🎬 Bili Whisper - Complete Setup & Testing Guide

> **Fast Bilibili Video Summarization Tool** using Whisper AI & LLM

## ⚡ 30-Second Quick Start

```bash
# 1. Install everything
cd "D:\apps\bili-whisper"
python install_dependencies.py

# 2. Start the Web UI
python run_webui.py

# 3. Open browser to http://localhost:5000
# 4. Paste a Bilibili video URL and click "开始处理"
```

That's it! 🚀

---

## 📋 Pre-Flight Checklist

Before starting, verify you have:

- [ ] Python 3.9+ installed
- [ ] Internet connection (for video download)
- [ ] At least 2GB free disk space
- [ ] Admin rights (for dependency installation)

**Check your setup:**
```bash
cd "D:\apps\bili-whisper"
python validate_system.py
```

This will verify all components and show what needs to be fixed.

---

## 🎯 Three Ways to Use Bili Whisper

### 1️⃣ Web UI (Easiest - Recommended) ⭐

**Best for:** Casual users, interactive use, visual feedback

```bash
python run_webui.py
```

Then open http://localhost:5000 in your browser.

**Features:**
- ✨ Beautiful modern interface
- 📊 Real-time progress bar
- 📋 Tabbed results (summary + transcript)
- 🔗 Copy & export results
- 🌙 Dark mode support

---

### 2️⃣ Command Line (Fastest)

**Best for:** Developers, automation, batch processing

**Single video:**
```bash
python bili_whisper.py "https://www.bilibili.com/video/BVxxxx"
```

**With options:**
```bash
python bili_whisper.py "URL" \
    --model base \
    --api-key sk-xxx \
    --output-dir outputs
```

**Batch processing:**
```bash
# Create urls.txt with one URL per line
python batch_process.py urls.txt
```

---

### 3️⃣ REST API (For Developers)

**Best for:** Integration with other apps, custom workflows

```bash
python app.py
```

API runs on http://localhost:5000/api

---

## 🔧 Installation & Setup

### Step 1: Check System Dependencies

```bash
# Check Python
python --version         # Should be 3.9+

# Check FFmpeg
ffmpeg -version         # Should show version

# If FFmpeg missing:
# Windows (Chocolatey): choco install ffmpeg
# macOS: brew install ffmpeg
# Linux: sudo apt-get install ffmpeg
```

### Step 2: Validate Project

```bash
cd "D:\apps\bili-whisper"
python validate_system.py
```

**Expected output:**
```
✓ All core files present
✓ Python packages verified
✓ System commands available
✓ Configuration correct
✓ ALL CHECKS PASSED!
```

### Step 3: Install Python Dependencies

```bash
# Automatic (recommended)
python install_dependencies.py

# Or manual
pip install -r requirements.txt
```

### Step 4: Verify Installation

```bash
# Check everything
python validate_system.py

# Should show all green checkmarks ✓
```

---

## 🚀 Starting the Web UI

### Method 1: Automatic (One Command)

```bash
python run_webui.py
```

This will:
1. Check all dependencies
2. Verify files exist
3. Start Flask server
4. Open browser automatically

### Method 2: Manual (For Debugging)

```bash
# Terminal 1: Start the server
python app_ui.py

# Terminal 2: Open browser manually
# Then visit http://localhost:5000
```

### Expected Startup Output

```
检查依赖...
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
 * Running on http://127.0.0.1:5000 (Press CTRL+C to quit)
```

---

## 🎬 Testing with a Video

### Test 1: Web UI Interface

1. Open http://localhost:5000 in browser
2. Check if page loads properly
3. Verify form displays with:
   - [ ] URL input field
   - [ ] Model dropdown
   - [ ] Optional API key field
   - [ ] "开始处理" button

### Test 2: Process a Video

1. Find a Bilibili video: https://www.bilibili.com/video/BVxxxx
2. Copy the URL
3. Paste into the Web UI
4. Select model: **`base`** (recommended for testing)
5. Click "开始处理"

### Expected Progress

```
Stage 1: 下载视频 (Downloading video)
  └─ 0-20 seconds depending on video size

Stage 2: 提取音频 (Extracting audio)
  └─ 5-10 seconds

Stage 3: 转录音频 (Transcribing audio)
  └─ 5-15 minutes for base model on 30-min video

Stage 4: 生成摘要 (Generating summary)
  └─ 2-3 seconds
```

### Expected Results

When complete, you should see:
- ✅ Summary tab with 200-500 word summary
- 📄 Transcript tab with full transcription
- 📥 Download button for JSON results
- 📋 Copy button to copy summary

---

## ⚙️ Configuration & Options

### Model Selection

| Model | Speed | Quality | Memory | Best For |
|-------|-------|---------|--------|----------|
| **tiny** ⚡⚡⚡ | 2 min | Good | 1GB | Quick testing |
| **base** ⚡⚡ | 7 min | Great | 2GB | **Recommended** |
| **small** ⚡ | 20 min | Excellent | 3GB | Better accuracy |
| **medium** | 40 min | Excellent | 5GB | High accuracy |
| **large** | 90+ min | Best | 10GB | Maximum quality |

**Recommendation:** Start with `base` model. It's fast and accurate.

### Advanced Options

**Enable OpenAI Summarization:**
```bash
# In Web UI: Paste API key in the form
# Or environment variable:
set OPENAI_API_KEY=sk-xxx
python run_webui.py
```

**Use CPU instead of GPU:**
Edit `bili_whisper.py` line 142:
```python
"--device", "cpu"  # Force CPU processing
```

**Change output directory:**
```bash
python run_webui.py --output-dir /path/to/results
```

---

## 📊 Understanding Results

### Output Files

Results are saved to `outputs/summaries/` with structure:

```json
{
  "title": "视频标题",
  "url": "https://www.bilibili.com/video/BVxxxx",
  "transcript_length": 5000,
  "summary_length": 350,
  "transcript": "音频转录文本（前500字）...",
  "summary": "AI生成的摘要..."
}
```

### Interpreting Results

- **Summary**: Key points and main ideas
- **Transcript**: Complete audio-to-text conversion
- **Character Count**: Indicates video content length

---

## 🔍 Troubleshooting

### Common Issues & Fixes

#### ❌ "FFmpeg not found"

**Solution:**
```bash
# Windows (Chocolatey)
choco install ffmpeg

# macOS
brew install ffmpeg

# Linux
sudo apt-get install ffmpeg
```

#### ❌ "Requested format is not available"

**Solution:**
```bash
pip install --upgrade yt-dlp
```

#### ❌ "Port 5000 already in use"

**Solution:**
Edit `app_ui.py`:
```python
app.run(host='127.0.0.1', port=5001)  # Change to 5001
```

#### ❌ "Out of memory"

**Solution:** Use smaller model
- Use `tiny` instead of `large`
- Or edit `bili_whisper.py` to use CPU: `--device cpu`

#### ❌ "CUDA out of memory"

**Solution:**
```bash
# Force CPU processing
# Edit bili_whisper.py line 142:
"--device", "cpu"
```

**For more issues**, see: `TROUBLESHOOTING.md`

---

## 📚 Documentation

| Document | Purpose | Read Time |
|----------|---------|-----------|
| **README.md** | Overview & quick start | 3 min |
| **CURRENT_STATUS.md** | Status & detailed testing | 5 min |
| **TROUBLESHOOTING.md** | Issue resolution | As needed |
| **PROJECT_SUMMARY.md** | Complete feature guide | 10 min |
| **WEBUI_README.md** | Web UI features | 5 min |
| **API_DOCS.md** | API documentation | 10 min |
| **DEPENDENCIES_INSTALL.md** | Installation guide | 10 min |

---

## 🚨 Before Reporting Issues

Try these first:

1. **Validate system:**
   ```bash
   python validate_system.py
   ```

2. **Update yt-dlp:**
   ```bash
   pip install --upgrade yt-dlp
   ```

3. **Check with different video:**
   Use a shorter, simpler video to test

4. **Try smaller model:**
   Use `tiny` model instead of `large`

5. **Check logs:**
   Watch the terminal output for error messages

---

## ✅ Success Criteria

Your setup is working correctly when:

- ✅ `python validate_system.py` shows all checks passed
- ✅ `python run_webui.py` starts without errors
- ✅ http://localhost:5000 loads in browser
- ✅ Form displays with all fields
- ✅ Processing completes for a test video
- ✅ Results display in summary tab
- ✅ JSON file saved to `outputs/summaries/`

---

## 🎓 Next Steps

### For Quick Testing (15 minutes)
1. Run `python validate_system.py` (2 min)
2. Run `python run_webui.py` (1 min)
3. Test with a short video (10 min)

### For Production Use
1. Review `WEBUI_README.md` (5 min)
2. Understand API endpoints in `API_DOCS.md` (10 min)
3. Configure for your use case
4. Process multiple videos

### For Development
1. Read `PROJECT_STRUCTURE.md` (5 min)
2. Understand codebase in `bili_whisper.py`
3. Extend or integrate into your system

---

## 📞 Quick Reference

```bash
# Validation
python validate_system.py

# Installation
python install_dependencies.py

# Run Web UI
python run_webui.py

# Run API
python app.py

# Command line
python bili_whisper.py "URL" --model base

# Batch processing
python batch_process.py urls.txt

# Update dependencies
pip install -r requirements.txt --upgrade
```

---

## 🎉 You're All Set!

Ready to summarize Bilibili videos?

```bash
python run_webui.py
```

Then open http://localhost:5000 and start processing! 🚀

---

**Status**: ✅ Ready to Use
**Last Updated**: 2025-12-12
**Version**: 1.0
