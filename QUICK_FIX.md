# 🔧 Bili Whisper - 快速修复指南

## 当前状态

✅ **已解决:**
- FFmpeg 已安装并正常工作
- Flask 依赖已安装
- 所有核心文件都已就位
- 磁盘空间充足 (311GB 可用)

❌ **需要修复:**
1. Whisper 和 PyTorch 未安装
2. 端口 5000 被占用

---

## 修复步骤

### 1️⃣ 安装 Whisper 和 PyTorch

```bash
# 安装 Whisper
pip install openai-whisper

# 安装 PyTorch (CPU 版本 - 最简单)
pip install torch torchaudio

# 或使用 requirements.txt 安装所有依赖
pip install -r requirements.txt
```

**预计时间:** 5-10 分钟（取决于网速）

### 2️⃣ 检查并释放端口 5000

**选项 A: 使用不同的端口**

编辑 `app_ui.py`，找到这一行（第 77 行左右）：

```python
app.run(host='127.0.0.1', port=5000)
```

改为：

```python
app.run(host='127.0.0.1', port=5001)  # 或任何其他可用端口
```

**选项 B: 杀死占用端口 5000 的进程**

```bash
# 查找占用端口 5000 的进程
netstat -ano | findstr :5000

# 找到 PID 后，杀死进程
taskkill /PID <PID> /F
```

### 3️⃣ 重新运行验证

```bash
python validate_system.py
```

所有检查应该都显示 ✓

---

## 完整安装命令

```bash
# 1. 进入项目目录
cd "D:\apps\bili-whisper"

# 2. 安装所有 Python 依赖
pip install -r requirements.txt

# 3. 验证安装
python validate_system.py

# 4. 启动 Web UI
python run_webui.py

# 5. 打开浏览器
# http://localhost:5000 (或 5001 如果改了端口)
```

---

## 快速测试

安装完毕后，您可以立即使用：

```bash
# 测试单个视频（命令行）
python bili_whisper.py "https://www.bilibili.com/video/BVxxxx" --model base

# 或启动 Web UI
python run_webui.py
# 然后打开浏览器到 http://localhost:5000
```

---

## 常见问题

### Q: Whisper 安装很慢？
A: 这是正常的。首次下载模型文件会需要时间。使用 `base` 模型在测试时最快。

### Q: 还是找不到 Whisper？
A: 运行 `pip install --upgrade openai-whisper`

### Q: PyTorch CPU 版本太大？
A: 是的，约 600MB。如果有 GPU，可以安装 GPU 版本（更快）。

### Q: 需要 GPU 吗？
A: 不需要。CPU 版本也能正常工作，只是处理速度会慢一些。
- CPU: 30分钟视频需要 5-10 分钟处理
- GPU: 30分钟视频需要 2-3 分钟处理（使用 tiny 模型）

---

## 下一步

✅ **立即运行:**
```bash
pip install -r requirements.txt
python validate_system.py
python run_webui.py
```

✅ **打开浏览器:**
```
http://localhost:5000
```

✅ **粘贴 Bilibili 视频链接并开始处理！**

---

**预计总耗时:** 15-20 分钟（包括依赖安装）

祝您使用愉快！🚀✨
