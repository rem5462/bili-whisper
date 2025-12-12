# Bili Whisper - Troubleshooting & FAQ

## 🚀 Quick Start

### Option 1: One-Click Setup (Recommended)
```bash
cd "D:\apps\bili-whisper"
python install_dependencies.py
python run_webui.py
```

### Option 2: Manual Setup
```bash
# 1. Install system dependencies
# Windows: choco install ffmpeg
# macOS: brew install ffmpeg
# Linux: sudo apt-get install ffmpeg

# 2. Install Python dependencies
pip install -r requirements.txt

# 3. Start the web UI
python run_webui.py
```

---

## ❓ FAQ

### Q: How long does it take to process a video?

**A:** Depends on video length and model used:

| Model | Speed | Quality | Memory | Time (30 min video) |
|-------|-------|---------|--------|-------------------|
| tiny  | Fast ⚡⚡⚡ | Good | ~1GB | ~2-3 minutes |
| base  | Medium ⚡⚡ | Great | ~2GB | ~5-10 minutes |
| small | Slow ⚡ | Excellent | ~3GB | ~15-20 minutes |
| medium | Very Slow | Best | ~5GB | ~30-45 minutes |
| large | Crawling | Ultimate | ~10GB | ~60+ minutes |

**Recommendation for testing**: Use `tiny` or `base`

---

### Q: Where are the results saved?

**A:** Results are saved in these locations:

```
outputs/
├── downloads/          # Downloaded videos
├── transcripts/        # Whisper output (JSON)
└── summaries/          # Final results (JSON + summary)
```

Each video gets a JSON file with:
- Video title
- URL
- Full transcript
- Summary
- Character counts

---

### Q: Can I use my own OpenAI API key?

**A:** Yes! Two methods:

**Method 1: Environment Variable**
```bash
set OPENAI_API_KEY=sk-your-key-here
python run_webui.py
```

**Method 2: Web UI Form**
Just paste your API key in the "API密钥 (可选)" field on the web interface.

If no API key is provided, the app uses local keyword-based summarization (fast, but less sophisticated).

---

### Q: What video formats does it support?

**A:** Any format that yt-dlp can download, including:
- ✅ MP4 (H.264, H.265)
- ✅ FLV
- ✅ WebM
- ✅ MKV
- ✅ All Bilibili video encodings

The app automatically detects and processes any format.

---

### Q: Can I process multiple videos at once?

**A:** Currently the UI processes one video at a time, but:
- You can submit multiple jobs and they'll queue
- Backend supports parallel processing
- Each job gets a unique task ID
- Check `/api/tasks` endpoint to see all jobs

For batch processing, use `batch_process.py`:
```bash
python batch_process.py urls.txt
```

---

### Q: Is my data private?

**A:** Yes! Unless you provide an OpenAI API key:
- All processing happens locally
- No data sent to external servers (except video download)
- Results stored in `outputs/` directory
- Transcripts saved as JSON files

If using OpenAI API for summarization:
- Only transcript text is sent to OpenAI
- No video files are uploaded
- Follows OpenAI's privacy policy

---

## 🔧 Troubleshooting

### ❌ "FFmpeg not found"

**Error message:**
```
ffmpeg: command not found
✗ FFmpeg未安装或不在PATH中
```

**Solution:**

**Windows (Chocolatey):**
```bash
choco install ffmpeg
```

**Windows (Scoop):**
```bash
scoop install ffmpeg
```

**Windows (Manual):**
1. Download from https://ffmpeg.org/download.html
2. Extract to a folder (e.g., `C:\ffmpeg`)
3. Add to PATH:
   - Right-click "This PC" → Properties
   - System → Advanced system settings
   - Environment Variables → Add `C:\ffmpeg\bin` to PATH
4. Restart terminal and verify: `ffmpeg -version`

**macOS:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt-get update
sudo apt-get install ffmpeg
```

---

### ❌ "yt-dlp not found"

**Error message:**
```
[WinError 2] 系统找不到指定的文件
```

**Solution:**
```bash
pip install --upgrade yt-dlp
```

Verify installation:
```bash
yt-dlp --version
```

---

### ❌ "Module not found: flask"

**Error message:**
```
ModuleNotFoundError: No module named 'flask'
```

**Solution:**
```bash
pip install flask flask-cors
```

Or install all dependencies:
```bash
pip install -r requirements.txt
```

---

### ❌ "Whisper command not found"

**Error message:**
```
whisper: command not found
Whisper未安装
```

**Solution:**
```bash
pip install openai-whisper
```

Verify installation:
```bash
whisper --version
```

---

### ❌ "Port 5000 already in use"

**Error message:**
```
OSError: [WinError 10048] Only one usage of each socket address
Address already in use
```

**Solution:**

**Option 1: Use different port**
Edit `app_ui.py`, find the line with `app.run(port=5000)` and change to:
```python
app.run(port=5001)  # or any other available port
```

**Option 2: Kill existing process**

Windows:
```bash
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

macOS/Linux:
```bash
lsof -i :5000
kill -9 <PID>
```

**Option 3: Restart computer** (nuclear option)

---

### ❌ "Requested format is not available"

**Error message:**
```
ERROR: [BiliBili] BVxxx: Requested format is not available
```

**Solution:**

This happens when yt-dlp format parameters don't match available formats.

**Steps to fix:**

1. **Update yt-dlp** (most common fix):
   ```bash
   pip install --upgrade yt-dlp
   ```

2. **Verify bili_whisper.py has correct format**:
   Open `bili_whisper.py` and check line 57 contains:
   ```python
   "-f", "bv*[ext=mp4]+ba[ext=m4a]/best[ext=mp4]/best",
   ```

3. **Test download directly**:
   ```bash
   yt-dlp -f "bv*[ext=mp4]+ba[ext=m4a]/best[ext=mp4]/best" \
       "https://www.bilibili.com/video/BVxxxx" --simulate
   ```

4. **If still failing**, get available formats:
   ```bash
   yt-dlp -F "https://www.bilibili.com/video/BVxxxx"
   ```
   Copy a working format code and notify us.

---

### ❌ "CUDA out of memory"

**Error message:**
```
RuntimeError: CUDA out of memory
```

**Solution:**

This happens when using large Whisper models on low-VRAM GPUs.

**Option 1: Use smaller model**
In Web UI, select `tiny` instead of `large`

**Option 2: Use CPU instead**
Edit `bili_whisper.py` line 142:
```python
"--device", "cpu"  # Force CPU
```

**Option 3: Enable GPU memory optimization**
```python
"--device", "cuda",
"--fp16",  # Add this line
```

---

### ❌ "Connection timeout"

**Error message:**
```
requests.exceptions.Timeout: Connection timeout
```

**Solution:**

Usually happens when:
1. Network connection is slow
2. Bilibili servers are down
3. Video is very large

**Steps:**
1. **Check internet connection**: Can you access bilibili.com?
2. **Try different video**: Some videos may be unavailable
3. **Increase retry count**: Edit `bili_whisper.py` line 60:
   ```python
   "-R", "10",  # Increase from 5 to 10
   ```
4. **Check firewall**: Some firewalls block yt-dlp. Try:
   ```bash
   yt-dlp --update-self
   yt-dlp --all-subs "https://www.bilibili.com/video/BVxxxx" --simulate
   ```

---

### ❌ "Templates directory not found"

**Error message:**
```
✗ templates/index.html (主页) - 缺失!
```

**Solution:**

1. **Verify files exist**:
   ```bash
   ls templates/
   ls static/
   ```

2. **Check you're in correct directory**:
   ```bash
   cd "D:\apps\bili-whisper"
   pwd  # or 'cd' on Windows
   ```

3. **Recreate files** (if missing):
   - Re-download the project
   - Or contact support with error details

4. **Check permissions**:
   ```bash
   # Windows
   icacls templates /grant Users:F
   icacls static /grant Users:F
   ```

---

### ❌ "No such file or directory"

**Error message:**
```
FileNotFoundError: [Errno 2] No such file or directory: 'outputs/downloads/xxx.mp4'
```

**Solution:**

1. **Create missing directories**:
   ```bash
   mkdir outputs
   mkdir outputs/downloads
   mkdir outputs/transcripts
   mkdir outputs/summaries
   ```

2. **Or let the app create them** (it should auto-create)

3. **Check disk space**:
   ```bash
   # Windows
   diskpart
   list disk
   select disk 0
   detail disk
   ```

---

## 📋 Performance Optimization Tips

### For Faster Processing:
1. **Use smaller model**: `tiny` instead of `large`
2. **Enable CUDA**: Make sure GPU is being used
3. **Close background apps**: Free up memory
4. **Use SSD**: Faster video file I/O
5. **Reduce video quality**: yt-dlp can download lower quality

### For Better Results:
1. **Use larger model**: `small` or `medium`
2. **Provide OpenAI API key**: Better summarization
3. **Choose clean audio videos**: Less background noise
4. **Longer videos**: Better context for summarization

### For Memory Efficiency:
1. **Use CPU**: `--device cpu` (slower but uses less VRAM)
2. **Use fp16**: Mixed precision (uses less VRAM, slightly slower)
3. **Reduce batch size**: Edit whisper parameters

---

## 🐛 Reporting Issues

If you encounter an issue not listed here:

1. **Collect error information**:
   ```bash
   # Show detailed error
   python run_webui.py  # Don't close window
   # Try to process video
   # Copy all error messages
   ```

2. **Check logs**:
   - Console output from `run_webui.py`
   - `outputs/` directory for any error files

3. **Provide:**
   - Bilibili video URL (if possible, a public one)
   - Full error message
   - Python version: `python --version`
   - OS: Windows/macOS/Linux
   - Output of `pip list` (installed packages)

---

## 📞 Support

For additional help:
- Check `CURRENT_STATUS.md` for testing procedures
- Review `WEBUI_README.md` for feature details
- Check `API_DOCS.md` for API endpoint documentation
- See `PROJECT_STRUCTURE.md` for file organization

---

**Last Updated**: 2025-12-12
**Version**: 1.0
