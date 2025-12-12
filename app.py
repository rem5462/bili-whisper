"""
Bili Whisper Web API
使用Flask提供Web接口
"""

import os
import json
from flask import Flask, request, jsonify
from werkzeug.utils import secure_filename
from bili_whisper import BiliWhisper
import logging

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024  # 500MB
app.config['UPLOAD_FOLDER'] = 'uploads'

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

whisper = BiliWhisper()


@app.route('/api/health', methods=['GET'])
def health():
    """健康检查"""
    return jsonify({"status": "ok"})


@app.route('/api/process', methods=['POST'])
def process_video():
    """
    处理视频

    请求体:
    {
        "url": "https://www.bilibili.com/video/BV...",
        "model": "base",
        "api_key": "sk-..."  (可选)
    }
    """
    try:
        data = request.get_json()

        if not data or 'url' not in data:
            return jsonify({"error": "缺少url参数"}), 400

        url = data.get('url')
        model = data.get('model', 'base')
        api_key = data.get('api_key') or os.getenv('OPENAI_API_KEY')

        if model not in ['tiny', 'base', 'small', 'medium', 'large']:
            return jsonify({"error": "无效的模型选择"}), 400

        # 异步处理（可选）
        result = whisper.process_video(url, model, api_key)

        return jsonify({
            "status": "success",
            "data": result
        })

    except Exception as e:
        logger.error(f"处理失败: {e}")
        return jsonify({
            "status": "error",
            "error": str(e)
        }), 500


@app.route('/api/models', methods=['GET'])
def get_models():
    """获取可用的Whisper模型"""
    return jsonify({
        "models": [
            {"name": "tiny", "speed": "very fast", "accuracy": "low"},
            {"name": "base", "speed": "fast", "accuracy": "medium"},
            {"name": "small", "speed": "medium", "accuracy": "good"},
            {"name": "medium", "speed": "slow", "accuracy": "very good"},
            {"name": "large", "speed": "very slow", "accuracy": "excellent"}
        ]
    })


@app.route('/api/summarize', methods=['POST'])
def summarize():
    """
    直接总结文本

    请求体:
    {
        "text": "转录文本...",
        "api_key": "sk-..."  (可选)
    }
    """
    try:
        data = request.get_json()

        if not data or 'text' not in data:
            return jsonify({"error": "缺少text参数"}), 400

        text = data.get('text')
        api_key = data.get('api_key') or os.getenv('OPENAI_API_KEY')

        summary = whisper.summarize_text(text, api_key)

        return jsonify({
            "status": "success",
            "original_length": len(text),
            "summary_length": len(summary),
            "summary": summary
        })

    except Exception as e:
        logger.error(f"总结失败: {e}")
        return jsonify({
            "status": "error",
            "error": str(e)
        }), 500


@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "API端点未找到"}), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({"error": "服务器内部错误"}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
