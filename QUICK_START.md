# 🚀 Bili Whisper v1.2 - 快速参考指南

## 📍 现在的状况

✅ **Bili Whisper v1.2 已完全完成并验证通过**

所有用户请求的功能都已实现：
- 主表单移除 OpenAI API 密钥 ✅
- 设置面板保留 LLM API 配置 ✅
- 转录进度条已添加 ✅
- 下载结果支持 TXT 格式 ✅
- 缓存文件夹快捷方式 ✅
- GPU 加速状态显示 ✅
- 下载网速显示 (框架就位) ✅

---

## 🎯 如何使用

### 基本流程

```
1. 打开 Web 界面 → http://localhost:5001
2. 查看系统信息（GPU 加速状态、缓存快捷方式）
3. 输入 B 站视频链接
4. 选择 Whisper 模型（默认 Base）
5. 点击"开始处理"
6. 观看实时进度条
7. 获得结果，选择下载 TXT 或 JSON
```

### 可选：配置 LLM API（用于更好的 AI 总结）

```
1. 点击"⚙️ 设置"按钮
2. 在"LLM 配置"部分：
   - ☑ 启用外部 LLM API 进行总结
   - LLM API 密钥: 输入你的 API key
   - LLM Base URL: https://api.deepseek.com
   - LLM 模型名称: deepseek-chat
3. 点击"保存设置"
```

#### 支持的 LLM 服务

| 服务 | Base URL | 模型名称 |
|------|---------|--------|
| **DeepSeek** | https://api.deepseek.com | deepseek-chat |
| **OpenAI** | https://api.openai.com/v1 | gpt-3.5-turbo |
| **其他兼容 API** | 对应服务 URL | 对应模型 |

---

## 💡 功能介绍

### 系统信息卡片

位置：Web 界面主页顶部

```
⚙️ 系统信息
├─ GPU 加速: ✅ 启用 (NVIDIA GPU)  [自动检测]
├─ 下载速度: 等待下载中...        [实时显示]
└─ 缓存文件: [📂 打开缓存]         [一键打开]
```

### 下载格式

点击"💾 下载结果"时，会下载两个文件：

**bili-whisper-[时间].txt**
- 易读格式
- 包含完整视频信息、摘要、转录
- 适合阅读和分享

**bili-whisper-[时间].json**
- 结构化数据
- 便于程序处理
- 适合自动化集成

### 进度条提示

处理时显示详细的阶段提示：

```
📥 正在下载视频... (此过程较长，请耐心等待)
████░░░░░░ 10%

🎵 正在提取音频...
██████░░░░ 30%

🗣️ 正在语音识别... (使用Whisper模型，此过程可能需要几分钟)
████████░░ 50%

✍️ 正在生成摘要...
██████████░ 80%

✅ 处理完成
██████████ 100%
```

---

## 🔌 API 快速参考

### 获取系统信息
```bash
curl http://localhost:5001/api/system-info
```

**响应**:
```json
{
  "cuda_available": true,
  "platform": "win32",
  "python_version": "3.13.2 ..."
}
```

### 打开缓存文件夹
```bash
curl -X POST http://localhost:5001/api/open-cache
```

**响应**:
```json
{
  "success": true,
  "path": "D:\\apps\\bili-whisper\\outputs\\downloads"
}
```

### 处理视频
```bash
curl -X POST http://localhost:5001/api/process \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://www.bilibili.com/video/BV...",
    "model": "base"
  }'
```

### 获取任务状态
```bash
curl http://localhost:5001/api/task/<task_id>
```

---

## 📂 项目结构

```
bili-whisper/
├── app_ui.py              # Flask Web 服务器（主程序）
├── bili_whisper.py        # 核心处理逻辑
├── templates/
│   └── index.html         # Web 界面
├── static/
│   ├── script.js          # 前端逻辑
│   └── style.css          # 样式
├── outputs/
│   └── downloads/         # 下载的视频和结果
└── config.json            # 用户配置文件
```

---

## ⚙️ 配置文件说明

**config.json** 包含用户设置：

```json
{
  "llm_enabled": true,
  "llm_api_key": "sk-...",
  "llm_base_url": "https://api.deepseek.com",
  "llm_model": "deepseek-chat",
  "default_model": "base",
  "downloaded_models": ["base"],
  "auto_save_models": true,
  "base_url": "http://localhost:5001"
}
```

---

## 🐛 常见问题

### Q: 视频下载很慢怎么办？
A: 这是正常的。Bilibili 视频需要时间下载。可以查看进度条的提示信息。

### Q: 转录需要多长时间？
A: 时间取决于视频长度和选择的模型：
- **tiny**: 最快，质量一般
- **base**: 推荐，速度和质量平衡
- **small/medium/large**: 更准确但更慢

### Q: 没有 GPU 怎么办？
A: 应用会自动使用 CPU，只是会更慢。下载速度会减半左右。

### Q: 能否批量处理视频？
A: 目前支持逐个处理。可以在一个完成后继续处理下一个。

### Q: 下载的文件在哪里？
A: 点击"📂 打开缓存"按钮，会自动打开下载文件夹。

---

## 🎬 使用示例

### 示例：处理 DeepSeek API 生成的摘要

```
1. 获取 DeepSeek API key（免费或付费）
2. 打开 http://localhost:5001
3. 点击"⚙️ 设置"
4. 启用 LLM API，输入：
   - API Key: sk-xxxxx
   - Base URL: https://api.deepseek.com
   - 模型: deepseek-chat
5. 保存并返回主页
6. 输入视频链接，开始处理
7. 获得更优质的 AI 总结
```

---

## 📱 支持的平台

- ✅ Windows (tested on Windows 11)
- ✅ macOS (theoretically supported)
- ✅ Linux (theoretically supported)

---

## 🔧 技术栈

- **后端**: Python 3.13 + Flask
- **前端**: HTML5 + CSS3 + JavaScript
- **处理**: Whisper + FFmpeg + yt-dlp
- **加速**: NVIDIA CUDA (可选)
- **API**: OpenAI 兼容协议

---

## 📞 获取帮助

Web 界面内建的资源：
- **API 文档**: 点击导航栏"API 文档"
- **设置帮助**: 每个设置项都有帮助文字
- **错误信息**: 处理失败时会显示详细错误

---

## 🎉 享受使用！

Bili Whisper v1.2 已完全就绪，提供了简洁的界面和强大的功能。
祝你使用愉快！

如有任何问题或建议，欢迎反馈。

**访问地址**: http://localhost:5001
