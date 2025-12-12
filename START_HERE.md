# 🎬 Bili Whisper - START HERE

> **Your complete guide to fast Bilibili video summarization**

## ⚡ 60-Second Start

```bash
cd "D:\apps\bili-whisper"
python validate_system.py      # Check if everything is ready (30 sec)
python run_webui.py            # Start the app (10 sec)
# Browser opens → http://localhost:5000 (20 sec)
# Paste Bilibili URL → Click button → Watch it work!
```

**That's it!** You're summarizing videos. 🚀

---

## 📖 Which Doc Should I Read?

### I have 5 minutes
```
→ Read this file (START_HERE.md)
→ Run: python run_webui.py
→ Done! Open http://localhost:5000
```

### I have 15 minutes
```
→ Read: SETUP_GUIDE.md
→ Run: python validate_system.py
→ Run: python run_webui.py
→ Test: Process a short video
```

### I have 1 hour
```
→ Read: PROJECT_SUMMARY.md
→ Read: WEBUI_README.md
→ Try: Different models and settings
→ Explore: All features
```

### I'm having problems
```
→ Run: python validate_system.py
→ Search: TROUBLESHOOTING.md
→ Follow: Solution steps
```

### I'm a developer
```
→ Read: API_DOCS.md
→ Read: PROJECT_STRUCTURE.md
→ Study: Code files
→ Build: Integrations
```

---

## ✅ What You Need

### System Requirements
- Python 3.9+
- FFmpeg (for audio extraction)
- 2GB free disk space
- Internet connection

### Check If You Have It
```bash
python --version              # Should be 3.9+
ffmpeg -version              # Should show version
```

### Missing Something?
```bash
# Install FFmpeg:
# Windows (Chocolatey): choco install ffmpeg
# macOS: brew install ffmpeg
# Linux: sudo apt-get install ffmpeg
```

---

## 🚀 Three Ways to Use

### 1. Web UI (Recommended) 🌐
**Best for:** Casual use, visual interface, no coding

```bash
python run_webui.py
# Then open: http://localhost:5000
```

### 2. Command Line ⌨️
**Best for:** Developers, automation

```bash
python bili_whisper.py "https://www.bilibili.com/video/BVxxxx"
```

### 3. REST API 🔌
**Best for:** Integration with other apps

```bash
python app.py
# Then: curl http://localhost:5000/api/...
```

---

## ✨ Features at a Glance

| Feature | Status |
|---------|--------|
| Download Bilibili videos | ✅ |
| Extract audio | ✅ |
| Transcribe with Whisper | ✅ |
| AI summarization | ✅ |
| Beautiful Web UI | ✅ |
| REST API | ✅ |
| Batch processing | ✅ |
| GPU support | ✅ |
| Dark mode | ✅ |

**Total: 25+ features**

---

## 📊 Processing Speed

| Model | Speed | Time (30 min) | Memory |
|-------|-------|---------------|--------|
| tiny | Fast | 2-3 min | 1GB |
| base | Medium | 5-10 min | 2GB |
| small | Slow | 15-20 min | 3GB |
| **Recommended** | **→ base** | **→ ⭐** | **→ ⭐** |

---

## 🆘 Troubleshooting

### Common Issues

**"FFmpeg not found"**
```bash
# Windows: choco install ffmpeg
# macOS: brew install ffmpeg
# Linux: sudo apt-get install ffmpeg
```

**"Port 5000 already in use"**
Edit `app_ui.py`, change `port=5000` to `port=5001`

**"Module not found"**
```bash
pip install -r requirements.txt
```

**"Video format not available"**
```bash
pip install --upgrade yt-dlp
```

**Need more help?**
→ See: `TROUBLESHOOTING.md`

---

## 📚 Documentation Map

```
START HERE ← You are here!
    ↓
INDEX.md ← Documentation guide
    ↓
Choose your path:

Path 1: Just Use It
  → SETUP_GUIDE.md
  → WEBUI_QUICK_START.md

Path 2: Understand It
  → PROJECT_SUMMARY.md
  → WEBUI_README.md
  → CURRENT_STATUS.md

Path 3: Troubleshoot It
  → TROUBLESHOOTING.md
  → FIXES_APPLIED.md
  → validate_system.py

Path 4: Integrate It
  → API_DOCS.md
  → PROJECT_STRUCTURE.md
```

---

## 🎯 Quick Commands

```bash
# System validation
python validate_system.py

# Install dependencies
python install_dependencies.py

# Start Web UI
python run_webui.py

# Single video (CLI)
python bili_whisper.py "URL" --model base

# Batch processing
python batch_process.py urls.txt

# Update yt-dlp (fixes format issues)
pip install --upgrade yt-dlp
```

---

## ✅ Getting Started Checklist

- [ ] Read this file (5 min)
- [ ] Run: `python validate_system.py`
- [ ] Check: All items show ✅
- [ ] If issues, check: `TROUBLESHOOTING.md`
- [ ] Run: `python run_webui.py`
- [ ] Open: http://localhost:5000
- [ ] Test: Submit a Bilibili video URL
- [ ] Celebrate: Watch it work! 🎉

---

## 🎓 Learning Paths

### 5-Minute Tutorial
1. Run `python run_webui.py` (1 min)
2. Open http://localhost:5000 (30 sec)
3. Submit test video (30 sec)
4. Watch results appear (3 min)

### 30-Minute Tutorial
1. Read: `SETUP_GUIDE.md` (5 min)
2. Run: `python validate_system.py` (2 min)
3. Try Web UI (5 min)
4. Try CLI (5 min)
5. Try different models (5 min)
6. Read: `PROJECT_SUMMARY.md` (3 min)

### 2-Hour Deep Dive
1. Read: `PROJECT_SUMMARY.md` (10 min)
2. Read: `WEBUI_README.md` (10 min)
3. Read: `API_DOCS.md` (15 min)
4. Hands-on testing (60 min)
5. Read: `PROJECT_STRUCTURE.md` (15 min)

---

## 🔧 Advanced Options

### Use Different Model
In Web UI: Select from dropdown (tiny, base, small, medium, large)

### Enable OpenAI Summarization
```bash
set OPENAI_API_KEY=sk-xxx
python run_webui.py
```

### Use CPU Instead of GPU
Edit `bili_whisper.py`, change:
```python
"--device", "cuda"  # to:
"--device", "cpu"
```

### Change Output Directory
```bash
python run_webui.py --output-dir /path/to/output
```

---

## 📍 What's Where?

```
Core Files
  bili_whisper.py     → Main processing engine
  app_ui.py           → Web interface
  app.py              → REST API

Web Interface
  templates/index.html → Main page
  templates/about.html → Info page
  static/style.css    → Styling
  static/script.js    → Interactivity

Startup
  run_webui.py        → Start Web UI (use this!)
  install_dependencies.py → Install packages

Documentation
  INDEX.md            → Master guide
  SETUP_GUIDE.md      → Full setup
  TROUBLESHOOTING.md  → Problem fixes
  And 13 more...      → Full coverage
```

---

## 🎊 You're Ready!

### Quick Start
```bash
python run_webui.py
# Then: http://localhost:5000
```

### If You Need Help
- Setup: `SETUP_GUIDE.md`
- Help: `TROUBLESHOOTING.md`
- Features: `PROJECT_SUMMARY.md`
- Docs: `INDEX.md`

### Next Step
```bash
python run_webui.py
```

**Then open http://localhost:5000 and start summarizing!** 🎬✨

---

**Status**: ✅ Ready to Use
**Version**: 1.0
**Last Updated**: 2025-12-12
