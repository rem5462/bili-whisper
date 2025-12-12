"""
Bili Whisper Web UI - 现代化网页界面
使用Flask提供Web接口和UI
"""

import os
import json
import threading
from pathlib import Path
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from bili_whisper import BiliWhisper
import logging
import subprocess
import sys

# 确保使用正确的目录
basedir = Path(__file__).parent.resolve()
template_folder = basedir / 'templates'
static_folder = basedir / 'static'
config_file = basedir / 'config.json'  # 配置文件路径

app = Flask(
    __name__,
    template_folder=str(template_folder),
    static_folder=str(static_folder),
    static_url_path='/static'
)

# 配置
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024  # 500MB
app.config['JSON_AS_ASCII'] = False

# 启用CORS
CORS(app)

# 日志配置
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 全局变量用于任务管理
whisper_instance = BiliWhisper()
task_queue = {}  # 存储任务状态
task_counter = 0
task_lock = threading.Lock()


class ConfigManager:
    """配置管理器 - 用于保存和加载用户配置"""

    def __init__(self, config_file: Path):
        self.config_file = config_file
        self.default_config = {
            "api_key": "",
            "base_url": "http://localhost:5001",
            "default_model": "base",
            "downloaded_models": ["base"],
            "auto_save_models": True,
            "llm_enabled": False,
            "llm_api_key": "",
            "llm_base_url": "https://api.openai.com/v1",
            "llm_model": "gpt-3.5-turbo"
        }
        self.config = self._load_config()

    def _load_config(self):
        """加载配置文件"""
        try:
            if self.config_file.exists():
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception as e:
            logger.warning(f"加载配置失败: {e}")
        return self.default_config.copy()

    def save_config(self):
        """保存配置文件"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.config, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            logger.error(f"保存配置失败: {e}")
            return False

    def get(self, key, default=None):
        """获取配置值"""
        return self.config.get(key, default)

    def set(self, key, value):
        """设置配置值"""
        self.config[key] = value
        return self.save_config()

    def get_all(self):
        """获取所有配置"""
        return self.config.copy()


# 初始化配置管理器
config_manager = ConfigManager(config_file)


def get_next_task_id():
    """获取下一个任务ID"""
    global task_counter
    with task_lock:
        task_counter += 1
        return str(task_counter)


def update_task_status(task_id, status, data=None):
    """更新任务状态"""
    with task_lock:
        if task_id in task_queue:
            task_queue[task_id]['status'] = status
            if data:
                task_queue[task_id].update(data)


# ======================== 前端路由 ========================

@app.route('/')
def index():
    """主页"""
    return render_template('index.html')


@app.route('/about')
def about():
    """关于页面"""
    return render_template('about.html')


# ======================== API路由 ========================

@app.route('/api/health', methods=['GET'])
def health():
    """健康检查"""
    return jsonify({"status": "ok", "version": "1.0.0"})


@app.route('/api/system-info', methods=['GET'])
def get_system_info():
    """获取系统信息"""
    try:
        import torch
        cuda_available = torch.cuda.is_available()
    except:
        cuda_available = False

    return jsonify({
        "cuda_available": cuda_available,
        "python_version": sys.version,
        "platform": sys.platform
    })


@app.route('/api/open-cache', methods=['POST'])
def open_cache():
    """打开缓存文件夹"""
    try:
        cache_path = basedir / 'outputs' / 'downloads'
        cache_path.mkdir(parents=True, exist_ok=True)

        if sys.platform == 'win32':
            # Windows
            os.startfile(str(cache_path))
        elif sys.platform == 'darwin':
            # macOS
            subprocess.Popen(['open', str(cache_path)])
        else:
            # Linux
            subprocess.Popen(['xdg-open', str(cache_path)])

        logger.info(f"打开缓存文件夹: {cache_path}")
        return jsonify({"success": True, "path": str(cache_path)})
    except Exception as e:
        logger.error(f"打开缓存文件夹失败: {e}")
        return jsonify({"success": False, "error": str(e)}), 500


@app.route('/api/models', methods=['GET'])
def get_models():
    """获取可用的Whisper模型"""
    return jsonify({
        "models": [
            {
                "name": "tiny",
                "speed": "very fast",
                "accuracy": "low",
                "size": "40MB",
                "description": "最快但准确度最低，适合快速测试"
            },
            {
                "name": "base",
                "speed": "fast",
                "accuracy": "medium",
                "size": "140MB",
                "description": "推荐使用，速度和准确度的最佳平衡"
            },
            {
                "name": "small",
                "speed": "medium",
                "accuracy": "good",
                "size": "480MB",
                "description": "较好的准确度，适合质量优先的场景"
            },
            {
                "name": "medium",
                "speed": "slow",
                "accuracy": "very good",
                "size": "1.5GB",
                "description": "很好的准确度，适合长视频"
            },
            {
                "name": "large",
                "speed": "very slow",
                "accuracy": "excellent",
                "size": "2.9GB",
                "description": "最高准确度，处理时间最长"
            }
        ]
    })


@app.route('/api/process', methods=['POST'])
def process_video():
    """
    处理B站视频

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

        url = data.get('url', '').strip()
        model = data.get('model', 'base')
        api_key = data.get('api_key') or os.getenv('OPENAI_API_KEY')

        if not url:
            return jsonify({"error": "URL不能为空"}), 400

        if model not in ['tiny', 'base', 'small', 'medium', 'large']:
            return jsonify({"error": f"无效的模型选择，支持: tiny, base, small, medium, large"}), 400

        # 创建任务
        task_id = get_next_task_id()
        task_queue[task_id] = {
            "id": task_id,
            "status": "processing",
            "url": url,
            "model": model,
            "progress": 0,
            "stage": "downloading",
            "result": None,
            "error": None
        }

        # 在后台处理视频
        thread = threading.Thread(
            target=_process_video_background,
            args=(task_id, url, model, api_key)
        )
        thread.daemon = True
        thread.start()

        return jsonify({
            "status": "started",
            "task_id": task_id,
            "message": "任务已启动，正在处理中..."
        }), 202

    except Exception as e:
        logger.error(f"处理失败: {e}")
        return jsonify({
            "status": "error",
            "error": str(e)
        }), 500


def _process_video_background(task_id, url, model, api_key):
    """后台处理视频"""
    try:
        update_task_status(task_id, "processing", {"stage": "downloading", "progress": 10})
        video_path, title = whisper_instance.download_video(url)

        update_task_status(task_id, "processing", {"stage": "extracting_audio", "progress": 30})
        audio_path = whisper_instance.extract_audio(video_path, title)

        update_task_status(task_id, "processing", {"stage": "transcribing", "progress": 50})
        transcript = whisper_instance.transcribe_audio(audio_path, title, model)

        update_task_status(task_id, "processing", {"stage": "summarizing", "progress": 80})

        # 获取LLM配置
        llm_enabled = config_manager.get('llm_enabled', False)
        llm_api_key = config_manager.get('llm_api_key', '') if llm_enabled else api_key
        llm_base_url = config_manager.get('llm_base_url', 'https://api.openai.com/v1')
        llm_model = config_manager.get('llm_model', 'gpt-3.5-turbo')

        # 传递LLM配置到summarize_text
        summary = whisper_instance.summarize_text(
            transcript,
            llm_api_key,
            llm_base_url=llm_base_url,
            llm_model=llm_model
        )

        result = {
            "title": title,
            "url": url,
            "transcript": transcript[:1000],  # 只返回前1000字
            "summary": summary,
            "transcript_length": len(transcript),
            "summary_length": len(summary)
        }

        update_task_status(task_id, "completed", {
            "progress": 100,
            "stage": "completed",
            "result": result
        })

    except Exception as e:
        logger.error(f"后台处理失败 (task_id={task_id}): {e}")
        update_task_status(task_id, "failed", {
            "error": str(e),
            "stage": "failed"
        })


@app.route('/api/task/<task_id>', methods=['GET'])
def get_task_status(task_id):
    """获取任务状态"""
    with task_lock:
        if task_id not in task_queue:
            return jsonify({"error": "任务不存在"}), 404

        task = task_queue[task_id]
        return jsonify(task)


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

        text = data.get('text', '').strip()
        api_key = data.get('api_key') or os.getenv('OPENAI_API_KEY')

        if not text:
            return jsonify({"error": "文本不能为空"}), 400

        # 获取LLM配置
        llm_enabled = config_manager.get('llm_enabled', False)
        llm_api_key = config_manager.get('llm_api_key', '') if llm_enabled else api_key
        llm_base_url = config_manager.get('llm_base_url', 'https://api.openai.com/v1')
        llm_model = config_manager.get('llm_model', 'gpt-3.5-turbo')

        summary = whisper_instance.summarize_text(
            text,
            llm_api_key,
            llm_base_url=llm_base_url,
            llm_model=llm_model
        )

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


@app.route('/api/tasks', methods=['GET'])
def get_all_tasks():
    """获取所有任务"""
    with task_lock:
        tasks = list(task_queue.values())
    return jsonify({"tasks": tasks})


# ======================== 配置管理 API ========================

@app.route('/api/config', methods=['GET'])
def get_config():
    """获取当前配置"""
    config = config_manager.get_all()
    # 不返回 API key 的完整值，只返回是否已设置
    config['api_key'] = "****" if config.get('api_key') else ""
    config['llm_api_key'] = "****" if config.get('llm_api_key') else ""
    return jsonify(config)


@app.route('/api/config', methods=['POST'])
def save_config():
    """保存配置"""
    try:
        data = request.get_json()

        # 更新配置字段
        if 'api_key' in data and data['api_key'] != "****":
            # 只有非掩码值才更新
            config_manager.set('api_key', data['api_key'])

        if 'base_url' in data:
            config_manager.set('base_url', data['base_url'])

        if 'default_model' in data:
            config_manager.set('default_model', data['default_model'])

        if 'auto_save_models' in data:
            config_manager.set('auto_save_models', data['auto_save_models'])

        # 新增: LLM配置字段
        if 'llm_enabled' in data:
            config_manager.set('llm_enabled', data['llm_enabled'])

        if 'llm_api_key' in data and data['llm_api_key'] != "****":
            # 只有非掩码值才更新
            config_manager.set('llm_api_key', data['llm_api_key'])

        if 'llm_base_url' in data:
            config_manager.set('llm_base_url', data['llm_base_url'])

        if 'llm_model' in data:
            config_manager.set('llm_model', data['llm_model'])

        return jsonify({
            "success": True,
            "message": "配置已保存",
            "config": config_manager.get_all()
        }), 200

    except Exception as e:
        logger.error(f"保存配置失败: {e}")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


@app.route('/api/config/models', methods=['GET'])
def get_downloaded_models():
    """获取已下载的模型列表"""
    models = config_manager.get('downloaded_models', ['base'])
    return jsonify({
        "downloaded_models": models,
        "default_model": config_manager.get('default_model')
    })


@app.route('/api/config/models', methods=['POST'])
def update_downloaded_models():
    """更新已下载的模型列表"""
    try:
        data = request.get_json()
        models = data.get('downloaded_models', [])
        config_manager.set('downloaded_models', models)

        return jsonify({
            "success": True,
            "downloaded_models": models
        }), 200
    except Exception as e:
        logger.error(f"更新模型列表失败: {e}")
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


# ======================== 错误处理 ========================

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "API端点未找到"}), 404


@app.errorhandler(500)
def server_error(error):
    return jsonify({"error": "服务器内部错误"}), 500


if __name__ == '__main__':
    print(f"📂 Template folder: {template_folder}")
    print(f"📂 Static folder: {static_folder}")
    app.run(debug=True, host='0.0.0.0', port=5001)
