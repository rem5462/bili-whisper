# Bili Whisper Web UI 使用指南

一个现代化的Web界面，用于处理B站视频、语音识别和内容摘要。

## 功能特点

### 🎨 用户界面
- 现代化、响应式的Web界面
- 深色模式支持
- 实时进度显示
- 直观的任务管理

### ⚙️ 核心功能
- 🎥 自动下载B站视频
- 🎵 智能音频提取
- 🗣️ 使用Whisper进行语音识别
- ✍️ AI文本总结
- 💾 结果下载和导出

### 🚀 技术特性
- 异步任务处理
- 实时进度跟踪
- 错误处理和恢复
- JSON格式输出
- RESTful API接口

## 快速开始

### 1. 安装依赖

```bash
pip install flask flask-cors
# 或安装所有依赖
pip install -r requirements.txt
```

### 2. 启动Web服务

```bash
python app_ui.py
```

默认访问地址: http://localhost:5000

### 3. 使用Web UI

1. 打开浏览器访问 http://localhost:5000
2. 在输入框中粘贴B站视频链接
3. 选择Whisper模型 (推荐: Base)
4. (可选) 输入OpenAI API密钥以获得更优质的摘要
5. 点击 "开始处理" 按钮
6. 等待处理完成，查看结果

## 界面说明

### 主要页面

#### 首页 (/)
- 视频URL输入框
- 模型选择下拉菜单
- API密钥输入 (可选)
- 实时进度显示
- 结果显示和操作

#### 关于页面 (/about)
- 项目介绍
- 技术栈说明
- 模型对比表格
- 常见问题 (FAQ)
- 系统要求
- 支持和反馈

### 功能模块

#### 处理表单
```html
<form>
  <input type="text" placeholder="视频URL">
  <select>
    <option>Base (推荐)</option>
    <option>Tiny</option>
    <option>Small</option>
    <option>Medium</option>
    <option>Large</option>
  </select>
  <input type="password" placeholder="API密钥 (可选)">
  <button type="submit">开始处理</button>
</form>
```

#### 进度显示
- 当前处理阶段显示
- 进度条动画
- 百分比指示

#### 结果展示
- 摘要标签页
- 转录标签页
- 视频信息展示
- 复制/下载按钮

## API接口

### POST /api/process
处理B站视频

**请求:**
```json
{
  "url": "https://www.bilibili.com/video/BV...",
  "model": "base",
  "api_key": "sk-..."  // 可选
}
```

**响应:**
```json
{
  "status": "started",
  "task_id": "1",
  "message": "任务已启动..."
}
```

### GET /api/task/<task_id>
获取任务状态和进度

**响应:**
```json
{
  "id": "1",
  "status": "processing",  // processing, completed, failed
  "progress": 50,
  "stage": "transcribing",  // downloading, extracting_audio, transcribing, summarizing
  "result": {
    "title": "视频标题",
    "summary": "...",
    "transcript": "...",
    "transcript_length": 5000,
    "summary_length": 500
  }
}
```

### GET /api/models
获取可用的Whisper模型

**响应:**
```json
{
  "models": [
    {
      "name": "tiny",
      "speed": "very fast",
      "accuracy": "low",
      "size": "40MB",
      "description": "最快但准确度最低..."
    },
    ...
  ]
}
```

### POST /api/summarize
直接总结文本 (无需下载和转录)

**请求:**
```json
{
  "text": "长文本...",
  "api_key": "sk-..."  // 可选
}
```

**响应:**
```json
{
  "status": "success",
  "original_length": 5000,
  "summary_length": 500,
  "summary": "..."
}
```

## 前端文件结构

```
static/
├── style.css          # 样式表 (1500+行, 包含响应式设计)
└── script.js          # 交互脚本 (400+行)

templates/
├── index.html         # 主页 (包含完整的HTML结构)
└── about.html         # 关于页面
```

### CSS特性
- 现代渐变背景
- Flexbox和Grid布局
- CSS变量用于颜色管理
- 动画和过渡效果
- 深色模式支持 (@media prefers-color-scheme)
- 打印样式支持

### JavaScript特性
- Axios HTTP客户端
- 异步请求处理
- 任务轮询机制
- 实时进度更新
- 剪贴板操作
- JSON导出功能
- 通知系统

## 样式自定义

### 颜色主题
在 `static/style.css` 中修改CSS变量:

```css
:root {
    --primary-color: #3b82f6;      /* 蓝色 */
    --secondary-color: #8b5cf6;    /* 紫色 */
    --success-color: #10b981;      /* 绿色 */
    --danger-color: #ef4444;       /* 红色 */
    --info-color: #06b6d4;         /* 青色 */
}
```

### 响应式断点
- 大屏幕: > 1200px
- 平板: 768px - 1200px
- 手机: < 768px

## 浏览器兼容性

支持所有现代浏览器:
- Chrome/Edge 60+
- Firefox 55+
- Safari 12+
- Opera 47+

不支持 IE11 (ES6+ 特性)

## 性能优化

### 前端优化
- 最小化 HTTP 请求数
- CSS 和 JS 内联优化
- 利用浏览器缓存
- 骨架屏加载

### 后端优化
- 异步任务处理
- 线程池管理
- 错误恢复机制
- 日志记录

## 部署建议

### 开发环境
```bash
python app_ui.py
```

### 生产环境 (使用Gunicorn)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app_ui:app
```

### Docker部署
```bash
docker build -t bili-whisper .
docker run -p 5000:5000 bili-whisper python app_ui.py
```

或使用 Docker Compose:
```bash
docker-compose up -d
```

## 故障排除

### 页面无法加载
- 检查Flask是否正确启动
- 确认端口5000未被占用
- 检查浏览器控制台错误信息

### 视频处理失败
- 验证B站链接格式是否正确
- 检查网络连接
- 查看后端日志获取详细错误信息

### 模型下载慢
- 正常现象，首次需要下载 140MB-2.9GB
- 可以手动预加载模型: `python -c "import whisper; whisper.load_model('base')"`

### 内存不足
- 使用较小的模型 (tiny/base)
- 处理较短的视频
- 增加系统RAM或使用GPU

## 高级功能

### 自定义样式
修改 `static/style.css` 文件来改变主题和样式

### 扩展功能
在 `app_ui.py` 中添加新的API端点:
```python
@app.route('/api/custom', methods=['POST'])
def custom_endpoint():
    # 你的代码
    return jsonify({...})
```

### 集成其他LLM
修改 `summarize_text()` 方法来支持:
- Claude API
- 本地LLM (Ollama)
- 其他开源模型

## 常见问题

**Q: 为什么处理这么慢？**
A: 取决于视频长度和选择的模型。可以使用 Tiny 模型快速处理，或安装 GPU 加速。

**Q: 能处理多个并发请求吗？**
A: 可以。每个请求都在后台异步处理。

**Q: 数据会保留多久？**
A: 默认保存在服务器上。可以修改代码改为定期清理。

**Q: 支持其他视频网站吗？**
A: 主要支持B站，但 yt-dlp 支持数百个网站，修改 URL 验证逻辑即可。

## 许可证

MIT License - 完全开源

## 更新日志

### v1.0.0 (2024年)
- ✨ 初始版本发布
- 📱 响应式Web UI
- 🎨 现代化设计
- 🔄 实时进度跟踪
- 💾 结果导出功能
- 📖 完整文档

## 支持

遇到问题?
- 查看错误提示
- 查看控制台日志
- 阅读完整文档
- 提交问题报告

---

祝你使用愉快! 🎬
