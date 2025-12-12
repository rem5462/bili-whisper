# 🚀 快速启动 Web UI

## 前置条件

确保你已安装以下依赖：

```bash
# 安装Flask和CORS支持
pip install flask flask-cors

# 或者安装所有依赖
pip install -r requirements.txt
```

## 启动方式

### 方式1: 使用启动脚本 (推荐)

```bash
cd /d/apps/bili-whisper
python run_webui.py
```

该脚本会自动：
- ✓ 检查Python依赖
- ✓ 验证文件结构
- ✓ 改变工作目录
- ✓ 自动打开浏览器
- ✓ 启动Flask服务

### 方式2: 直接运行Flask应用

```bash
cd /d/apps/bili-whisper
python app_ui.py
```

### 方式3: 生产环境 (使用Gunicorn)

```bash
# 安装Gunicorn
pip install gunicorn

# 运行服务
cd /d/apps/bili-whisper
gunicorn -w 4 -b 0.0.0.0:5000 app_ui:app
```

## 访问Web UI

启动后，打开浏览器访问：

```
http://localhost:5000
```

或者：
- 主页: http://localhost:5000/
- 关于页面: http://localhost:5000/about

## 常见问题

### Q: 提示找不到Flask
**A:** 运行以下命令安装Flask
```bash
pip install flask flask-cors
```

### Q: 提示端口5000已被占用
**A:** 修改app_ui.py最后一行的端口号：
```python
app.run(debug=True, host='0.0.0.0', port=8000)  # 改为8000
```

### Q: 页面无法加载CSS和JavaScript
**A:** 确保你在bili-whisper目录下运行脚本，run_webui.py会自动处理这个问题

### Q: 如何停止服务
**A:** 在终端按 `Ctrl+C` 停止服务

## API 测试

启动后可以测试API：

```bash
# 健康检查
curl http://localhost:5000/api/health

# 获取模型列表
curl http://localhost:5000/api/models

# 处理视频 (示例)
curl -X POST http://localhost:5000/api/process \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://www.bilibili.com/video/BV...",
    "model": "base"
  }'
```

## 下一步

1. 打开Web UI
2. 输入B站视频链接
3. 选择Whisper模型
4. 点击"开始处理"
5. 等待处理完成
6. 查看结果、复制或下载

祝你使用愉快！🎬
