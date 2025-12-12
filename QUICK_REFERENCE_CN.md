# 🎬 Bili Whisper 快速参考卡 (中文)

## 🚀 30秒快速开始

```bash
cd "D:\apps\bili-whisper"
python run_webui.py
```

打开浏览器 → `http://localhost:5001`

---

## 📋 完整步骤

1. **启动应用** (10秒)
   ```bash
   python run_webui.py
   ```

2. **打开网页** (自动或手动)
   ```
   http://localhost:5001
   ```

3. **输入视频链接**
   - 复制 B站视频链接
   - 粘贴到表单

4. **选择模型**
   - 推荐: `base` ⭐
   - 快速: `tiny`
   - 准确: `small`

5. **开始处理**
   - 点击"开始处理"按钮
   - 等待 5-10 分钟

6. **查看结果**
   - 查看总结
   - 复制或下载

---

## 💻 其他命令

```bash
# 验证系统
python validate_system.py

# 单个视频处理 (命令行)
python bili_whisper.py "https://www.bilibili.com/video/BVxxxx"

# 批量处理
python batch_process.py urls.txt

# 启动 REST API
python app.py
```

---

## 🔧 如果出现问题

### FFmpeg 问题
```bash
# Windows
choco install ffmpeg

# macOS
brew install ffmpeg

# Linux
sudo apt-get install ffmpeg
```

### 依赖问题
```bash
pip install -r requirements.txt
```

### 端口被占用
编辑 `app_ui.py`，改 5001 为其他端口

### yt-dlp 格式错误
```bash
pip install --upgrade yt-dlp
```

---

## 📊 模型选择

| 模型 | 速度 | 质量 | 内存 |
|------|------|------|------|
| tiny | 最快 | 较低 | 1GB |
| **base** | 中 | **好** | **2GB** |
| small | 慢 | 很好 | 3GB |
| medium | 很慢 | 最好 | 5GB |
| large | 极慢 | 最优 | 10GB |

---

## ⏱️ 处理时间 (30分钟视频)

- tiny: 2-3 分钟
- **base: 5-10 分钟** ⭐
- small: 15-20 分钟
- medium: 30-45 分钟
- large: 60+ 分钟

---

## 📁 项目目录结构

```
bili-whisper/
├── bili_whisper.py         主程序
├── app_ui.py              Web 界面
├── run_webui.py           启动脚本
├── requirements.txt       依赖列表
├── validate_system.py     验证脚本
├── templates/
│   ├── index.html         主页
│   └── about.html         关于页
├── static/
│   ├── style.css          样式
│   └── script.js          脚本
└── outputs/               输出目录
    ├── downloads/         下载的视频
    ├── transcripts/       转录文本
    └── summaries/         最终结果
```

---

## 🎯 常见问题解答

**Q: 首次使用需要多长时间？**
A: 首次会下载模型文件（~100-300MB），之后使用就快了。

**Q: 需要网络吗？**
A: 需要。用于下载视频和 Whisper 模型。

**Q: 需要 API 密钥吗？**
A: 不需要。本地处理完全支持。

**Q: 能处理多长视频？**
A: 理论上无限长，但很长的视频会很慢。

**Q: 准确率怎样？**
A: 约 95% (清晰音频)。背景音噪会降低准确率。

**Q: 支持其他语言吗？**
A: 支持。Whisper 支持 99 种语言。

**Q: 结果保存在哪？**
A: `outputs/summaries/` 目录中的 JSON 文件。

---

## 🔗 重要链接

- 项目主页: `http://localhost:5001`
- API 文档: 查看 `API_DOCS.md`
- 完整指南: 查看 `SETUP_GUIDE.md`
- 问题排查: 查看 `TROUBLESHOOTING.md`

---

## ✅ 检查清单

启动前确认：

- [ ] Python 3.9+ 已安装
- [ ] FFmpeg 已安装 (`ffmpeg -version`)
- [ ] 依赖已安装 (`pip install -r requirements.txt`)
- [ ] 磁盘空间 > 2GB
- [ ] 网络连接正常

---

## 🎊 立即开始！

```bash
cd "D:\apps\bili-whisper" && python run_webui.py
```

**然后打开**: `http://localhost:5001`

---

**版本**: 1.0
**更新**: 2025-12-12
**状态**: ✅ 就绪
