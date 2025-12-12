# Bili Whisper - API文档

## Web API接口

### 基础信息

- **基础URL**: `http://localhost:5000`
- **内容类型**: `application/json`
- **身份验证**: 无（可选通过API密钥）

---

## 端点

### 1. 健康检查

```
GET /api/health
```

**响应** (200):
```json
{
  "status": "ok"
}
```

---

### 2. 处理B站视频

```
POST /api/process
```

**请求体**:
```json
{
  "url": "https://www.bilibili.com/video/BV1xx411c7mD",
  "model": "base",
  "api_key": "sk-xxx..."
}
```

**参数说明**:
- `url` (必需): B站视频链接
- `model` (可选): Whisper模型 (tiny/base/small/medium/large，默认: base)
- `api_key` (可选): OpenAI API密钥，用于更好的总结

**响应** (200):
```json
{
  "status": "success",
  "data": {
    "title": "视频标题",
    "url": "https://www.bilibili.com/video/...",
    "timestamp": "2024-01-01T12:00:00",
    "transcript_length": 5000,
    "summary_length": 200,
    "transcript": "视频转录的前500个字...",
    "summary": "AI生成的摘要..."
  }
}
```

**错误响应** (500):
```json
{
  "status": "error",
  "error": "错误详情"
}
```

---

### 3. 获取可用模型

```
GET /api/models
```

**响应** (200):
```json
{
  "models": [
    {
      "name": "tiny",
      "speed": "very fast",
      "accuracy": "low"
    },
    {
      "name": "base",
      "speed": "fast",
      "accuracy": "medium"
    },
    ...
  ]
}
```

---

### 4. 总结文本

```
POST /api/summarize
```

直接对转录文本进行总结（跳过下载和转录步骤）

**请求体**:
```json
{
  "text": "长文本内容...",
  "api_key": "sk-xxx..."
}
```

**参数说明**:
- `text` (必需): 要总结的文本
- `api_key` (可选): OpenAI API密钥

**响应** (200):
```json
{
  "status": "success",
  "original_length": 5000,
  "summary_length": 200,
  "summary": "总结内容..."
}
```

---

## 使用示例

### Python

```python
import requests

# 处理视频
response = requests.post('http://localhost:5000/api/process', json={
    'url': 'https://www.bilibili.com/video/BV1xx411c7mD',
    'model': 'base'
})

result = response.json()
print(result['data']['summary'])

# 总结文本
response = requests.post('http://localhost:5000/api/summarize', json={
    'text': '长文本...',
    'api_key': 'sk-xxx'
})

summary = response.json()['summary']
```

### cURL

```bash
# 处理视频
curl -X POST http://localhost:5000/api/process \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://www.bilibili.com/video/BV1xx411c7mD",
    "model": "base"
  }'

# 总结文本
curl -X POST http://localhost:5000/api/summarize \
  -H "Content-Type: application/json" \
  -d '{
    "text": "长文本...",
    "api_key": "sk-xxx"
  }'
```

### JavaScript/Fetch

```javascript
// 处理视频
const response = await fetch('http://localhost:5000/api/process', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    url: 'https://www.bilibili.com/video/BV1xx411c7mD',
    model: 'base'
  })
});

const result = await response.json();
console.log(result.data.summary);
```

---

## 错误处理

### 常见错误

| 状态码 | 错误 | 原因 |
|--------|------|------|
| 400 | 缺少url参数 | 请求体中没有url字段 |
| 400 | 无效的模型选择 | 选择了不支持的模型 |
| 404 | API端点未找到 | 请求的路径不存在 |
| 500 | 服务器内部错误 | 处理过程中发生错误 |

### 错误响应示例

```json
{
  "error": "缺少url参数"
}
```

---

## 部署和运行

### 开发模式

```bash
python app.py
# 访问 http://localhost:5000
```

### 生产模式（使用Gunicorn）

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### Docker

```bash
# 构建镜像
docker build -t bili-whisper .

# 运行容器
docker run -p 5000:5000 \
  -e OPENAI_API_KEY=sk-xxx \
  -v $(pwd)/outputs:/app/outputs \
  bili-whisper python app.py
```

### Docker Compose

```bash
docker-compose up -d
```

---

## 性能建议

1. **模型选择**:
   - 实时性要求高 → 使用 `tiny`
   - 平衡考虑 → 使用 `base` (推荐)
   - 准确性重要 → 使用 `small` 或 `medium`

2. **并发处理**:
   - 单个请求可能耗时数分钟
   - 建议使用异步队列处理（见下文）

3. **GPU加速**:
   - 确保安装了CUDA和对应版本的PyTorch
   - 可以提升10-50倍的处理速度

---

## 高级配置

### 异步处理（使用Celery）

```python
from celery import Celery

app = Celery('bili_whisper')

@app.task
def process_video_async(url, model='base', api_key=None):
    whisper = BiliWhisper()
    return whisper.process_video(url, model, api_key)

# 在Flask路由中：
from flask import request, jsonify

@app.route('/api/process-async', methods=['POST'])
def process_video_async_api():
    data = request.get_json()
    task = process_video_async.delay(
        data['url'],
        data.get('model', 'base'),
        data.get('api_key')
    )
    return jsonify({'task_id': task.id})
```

---

## 常见问题

**Q: API响应太慢？**
A: 这是正常的。30分钟的视频用base模型可能需要15-30分钟处理。考虑使用tiny模型或启用GPU加速。

**Q: 能处理多个并发请求吗？**
A: 可以，但需要配置合适的worker数量。使用Gunicorn时指定 `-w` 参数。

**Q: 如何部署到生产环境？**
A: 建议使用Docker + 反向代理（Nginx）+ 异步队列（Celery）的组合。

---

## 许可证

MIT
