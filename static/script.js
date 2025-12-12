/* ===================== 全局变量 ===================== */

let currentTaskId = null;
let progressInterval = null;
const models = {};

/* ===================== 初始化 ===================== */

document.addEventListener('DOMContentLoaded', () => {
    loadModels();
    loadSettings();  // 加载设置
    setupFormListener();
    setupModelListener();
    initSystemInfo();  // 初始化系统信息
});

/* ===================== 加载模型信息 ===================== */

async function loadModels() {
    try {
        const response = await axios.get('/api/models');
        const modelsData = response.data.models;

        // 保存模型信息
        modelsData.forEach(model => {
            models[model.name] = model;
        });

        // 更新模型信息
        updateModelInfo();
    } catch (error) {
        console.error('加载模型失败:', error);
    }
}

function updateModelInfo() {
    const selectElement = document.getElementById('modelSelect');
    const selectedModel = selectElement.value;
    const modelInfo = document.getElementById('modelInfo');

    if (models[selectedModel]) {
        const info = models[selectedModel];
        modelInfo.textContent = `${info.description} (大小: ${info.size})`;
    }
}

function setupModelListener() {
    document.getElementById('modelSelect').addEventListener('change', updateModelInfo);
}

/* ===================== 表单提交 ===================== */

function setupFormListener() {
    const form = document.getElementById('processForm');
    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        await submitForm();
    });
}

async function submitForm() {
    const videoUrl = document.getElementById('videoUrl').value.trim();
    const model = document.getElementById('modelSelect').value;

    // 验证
    if (!videoUrl) {
        showError('请输入视频链接');
        return;
    }

    if (!isValidBiliUrl(videoUrl)) {
        showError('请输入有效的B站视频链接 (BV号或AV号)');
        return;
    }

    // 清除之前的结果
    clearResults();

    // 显示进度
    showProgress();

    try {
        // 发送请求
        const response = await axios.post('/api/process', {
            url: videoUrl,
            model: model
        });

        const taskId = response.data.task_id;
        currentTaskId = taskId;

        // 开始轮询任务状态
        pollTaskStatus(taskId);

    } catch (error) {
        clearProgress();
        const errorMsg = error.response?.data?.error || error.message;
        showError(errorMsg);
    }
}

function isValidBiliUrl(url) {
    // 检查是否包含B站特征
    return url.includes('bilibili.com') ||
           url.match(/BV\w+/) ||
           url.match(/av\d+/i);
}

/* ===================== 轮询任务状态 ===================== */

async function pollTaskStatus(taskId) {
    if (progressInterval) {
        clearInterval(progressInterval);
    }

    // 立即检查一次
    checkTaskStatus(taskId);

    // 每1秒检查一次
    progressInterval = setInterval(() => {
        checkTaskStatus(taskId);
    }, 1000);
}

async function checkTaskStatus(taskId) {
    try {
        const response = await axios.get(`/api/task/${taskId}`);
        const task = response.data;

        // 更新进度
        updateProgress(task);

        // 检查是否完成
        if (task.status === 'completed') {
            clearInterval(progressInterval);
            progressInterval = null;
            showResult(task.result);
        } else if (task.status === 'failed') {
            clearInterval(progressInterval);
            progressInterval = null;
            showError(task.error);
        }

    } catch (error) {
        console.error('获取任务状态失败:', error);
    }
}

/* ===================== 进度更新 ===================== */

function updateProgress(task) {
    const stageText = getStageText(task.stage);
    document.getElementById('currentStage').textContent = stageText;
    document.getElementById('progressBar').style.width = task.progress + '%';
    document.getElementById('progressPercent').textContent = task.progress + '%';
}

function getStageText(stage) {
    const stageMap = {
        'downloading': '📥 正在下载视频... (此过程较长，请耐心等待)',
        'extracting_audio': '🎵 正在提取音频...',
        'transcribing': '🗣️ 正在语音识别... (使用Whisper模型，此过程可能需要几分钟)',
        'summarizing': '✍️ 正在生成摘要...',
        'completed': '✅ 处理完成',
        'failed': '❌ 处理失败'
    };
    return stageMap[stage] || '⏳ 处理中...';
}

function showProgress() {
    document.getElementById('progressContainer').style.display = 'block';
    document.getElementById('resultContainer').style.display = 'none';
    document.getElementById('errorContainer').style.display = 'none';
}

function clearProgress() {
    if (progressInterval) {
        clearInterval(progressInterval);
        progressInterval = null;
    }
    document.getElementById('progressContainer').style.display = 'none';
}

/* ===================== 结果显示 ===================== */

function showResult(result) {
    clearProgress();

    // 更新结果信息
    document.getElementById('resultTitle').textContent = '✅ 处理完成';
    document.getElementById('resultVideoTitle').textContent = result.title || '-';
    document.getElementById('resultTranscriptLen').textContent = result.transcript_length.toLocaleString();
    document.getElementById('resultSummaryLen').textContent = result.summary_length.toLocaleString();

    // 更新内容
    document.getElementById('resultSummary').textContent = result.summary;
    document.getElementById('resultTranscript').textContent = result.transcript;

    // 显示结果卡片
    document.getElementById('resultContainer').style.display = 'block';
    document.getElementById('errorContainer').style.display = 'none';

    // 滚动到结果
    setTimeout(() => {
        document.getElementById('resultContainer').scrollIntoView({ behavior: 'smooth' });
    }, 300);
}

function showError(message) {
    clearProgress();
    document.getElementById('errorMessage').textContent = message;
    document.getElementById('errorContainer').style.display = 'block';
    document.getElementById('resultContainer').style.display = 'none';

    // 滚动到错误
    setTimeout(() => {
        document.getElementById('errorContainer').scrollIntoView({ behavior: 'smooth' });
    }, 300);
}

function clearResults() {
    document.getElementById('resultContainer').style.display = 'none';
    document.getElementById('errorContainer').style.display = 'none';
    clearProgress();
    currentTaskId = null;
}

/* ===================== 标签切换 ===================== */

function switchTab(tabName) {
    // 隐藏所有标签内容
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });

    // 移除所有按钮的active类
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });

    // 显示选中的标签
    if (tabName === 'summary') {
        document.getElementById('summaryTab').classList.add('active');
        document.querySelectorAll('.tab-btn')[0].classList.add('active');
    } else if (tabName === 'transcript') {
        document.getElementById('transcriptTab').classList.add('active');
        document.querySelectorAll('.tab-btn')[1].classList.add('active');
    }
}

/* ===================== 复制功能 ===================== */

function copyToClipboard(type) {
    let text = '';
    let label = '';

    if (type === 'summary') {
        text = document.getElementById('resultSummary').textContent;
        label = '摘要';
    } else if (type === 'transcript') {
        text = document.getElementById('resultTranscript').textContent;
        label = '转录';
    }

    if (!text) return;

    navigator.clipboard.writeText(text).then(() => {
        showNotification(`✅ ${label}已复制到剪贴板!`, 'success');
    }).catch(err => {
        console.error('复制失败:', err);
        showNotification('❌ 复制失败，请重试', 'error');
    });
}

/* ===================== 下载功能 ===================== */

function downloadResult() {
    const title = document.getElementById('resultVideoTitle').textContent;
    const summary = document.getElementById('resultSummary').textContent;
    const transcript = document.getElementById('resultTranscript').textContent;
    const timestamp = new Date().toISOString();

    // 生成TXT格式内容
    const txtContent = `
Bili Whisper 处理结果
${new Date().toLocaleString('zh-CN')}
================================================================================

【视频信息】
标题: ${title}
生成时间: ${timestamp}

【摘要】
${summary}

================================================================================
【完整转录】
${transcript}

================================================================================
生成工具: Bili Whisper
官网: https://github.com/
    `.trim();

    // 保存为TXT
    downloadFile(txtContent, `bili-whisper-${Date.now()}.txt`, 'text/plain');

    // 同时保存JSON版本
    const jsonResult = {
        title: title,
        summary: summary,
        transcript: transcript,
        timestamp: timestamp
    };
    downloadFile(JSON.stringify(jsonResult, null, 2), `bili-whisper-${Date.now()}.json`, 'application/json');

    showToast('✅ 结果已下载 (TXT 和 JSON 格式)!', 'success');
}

function downloadFile(content, filename, mimeType) {
    const blob = new Blob([content], { type: mimeType + ';charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = filename;
    link.click();
    URL.revokeObjectURL(url);
}

/* ===================== 通知 ===================== */

function showNotification(message, type = 'info') {
    // 创建通知元素
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: ${type === 'success' ? '#10b981' : '#ef4444'};
        color: white;
        padding: 1rem 1.5rem;
        border-radius: 8px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
        z-index: 2000;
        animation: slideIn 0.3s ease;
        max-width: 300px;
    `;

    document.body.appendChild(notification);

    // 3秒后移除
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => {
            notification.remove();
        }, 300);
    }, 3000);
}

// 别名：支持 showToast 调用
function showToast(message, type = 'info') {
    showNotification(message, type);
}

/* ===================== API文档 ===================== */

function showAPIDoc() {
    document.getElementById('apiDocModal').style.display = 'flex';
}

function closeAPIDoc() {
    document.getElementById('apiDocModal').style.display = 'none';
}

// 点击模态框外部关闭
document.addEventListener('click', (e) => {
    const modal = document.getElementById('apiDocModal');
    if (e.target === modal) {
        closeAPIDoc();
    }
});

/* ===================== 动画 ===================== */

const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(400px);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }

    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(400px);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

/* ===================== 工具函数 ===================== */

function formatTime(seconds) {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins}:${secs.toString().padStart(2, '0')}`;
}

function formatBytes(bytes) {
    const units = ['B', 'KB', 'MB', 'GB'];
    let size = bytes;
    let unitIndex = 0;

    while (size >= 1024 && unitIndex < units.length - 1) {
        size /= 1024;
        unitIndex++;
    }

    return `${size.toFixed(2)} ${units[unitIndex]}`;
}

/* ===================== 设置管理 ===================== */

async function loadSettings() {
    // 加载设置面板的数据
    try {
        const response = await axios.get('/api/config');
        const config = response.data;

        // 填充设置表单
        document.getElementById('apiKeyInput').value = '';  // 不显示真实值
        document.getElementById('baseUrlInput').value = config.base_url || 'http://localhost:5001';
        document.getElementById('defaultModelSelect').value = config.default_model || 'base';
        document.getElementById('autoSaveModels').checked = config.auto_save_models !== false;

        // 加载LLM配置
        document.getElementById('llmEnabledCheckbox').checked = config.llm_enabled || false;
        document.getElementById('llmApiKeyInput').value = '';  // 不显示真实值
        document.getElementById('llmBaseUrlInput').value = config.llm_base_url || 'https://api.openai.com/v1';
        document.getElementById('llmModelInput').value = config.llm_model || 'gpt-3.5-turbo';

        // 加载已下载的模型
        loadDownloadedModels(config.downloaded_models);
    } catch (error) {
        console.error('加载设置失败:', error);
    }
}

function loadDownloadedModels(models) {
    // 加载已下载的模型列表
    const container = document.getElementById('downloadedModelsContainer');
    container.innerHTML = '';

    const allModels = ['tiny', 'base', 'small', 'medium', 'large'];
    allModels.forEach(model => {
        const checkbox = document.createElement('input');
        checkbox.type = 'checkbox';
        checkbox.value = model;
        checkbox.id = `model-${model}`;
        checkbox.checked = models && models.includes(model);

        const label = document.createElement('label');
        label.htmlFor = `model-${model}`;
        label.textContent = `${model}模型`;

        const div = document.createElement('div');
        div.className = 'checkbox-group';
        div.appendChild(checkbox);
        div.appendChild(label);

        container.appendChild(div);
    });
}

async function saveSettings() {
    // 保存设置
    try {
        const apiKey = document.getElementById('apiKeyInput').value;
        const baseUrl = document.getElementById('baseUrlInput').value;
        const defaultModel = document.getElementById('defaultModelSelect').value;
        const autoSaveModels = document.getElementById('autoSaveModels').checked;

        // 新增: LLM配置
        const llmEnabled = document.getElementById('llmEnabledCheckbox').checked;
        const llmApiKey = document.getElementById('llmApiKeyInput').value;
        const llmBaseUrl = document.getElementById('llmBaseUrlInput').value;
        const llmModel = document.getElementById('llmModelInput').value;

        // 收集已选中的模型
        const downloadedModels = [];
        document.querySelectorAll('#downloadedModelsContainer input[type="checkbox"]:checked').forEach(checkbox => {
            downloadedModels.push(checkbox.value);
        });

        const response = await axios.post('/api/config', {
            api_key: apiKey || undefined,
            base_url: baseUrl,
            default_model: defaultModel,
            auto_save_models: autoSaveModels,
            downloaded_models: downloadedModels,
            llm_enabled: llmEnabled,
            llm_api_key: llmApiKey || undefined,
            llm_base_url: llmBaseUrl,
            llm_model: llmModel
        });

        if (response.data.success) {
            showToast('✅ 设置已保存', 'success');
            closeSettings();
        }
    } catch (error) {
        console.error('保存设置失败:', error);
        showToast('❌ 设置保存失败', 'error');
    }
}

function showSettings() {
    // 显示设置面板
    loadSettings();
    document.getElementById('settingsModal').style.display = 'flex';
}

function closeSettings() {
    // 关闭设置面板
    document.getElementById('settingsModal').style.display = 'none';
}

/* ===================== 系统信息 ===================== */

async function initSystemInfo() {
    // 初始化系统信息
    try {
        const response = await axios.get('/api/system-info');
        const info = response.data;

        // 显示GPU加速状态
        const cudaStatus = document.getElementById('cudaStatus');
        if (info.cuda_available) {
            cudaStatus.textContent = '✅ 启用 (NVIDIA GPU)';
            cudaStatus.style.color = '#10b981';
        } else {
            cudaStatus.textContent = '❌ 未启用 (使用CPU)';
            cudaStatus.style.color = '#ef4444';
        }

        // 显示下载速度占位符
        const speedElement = document.getElementById('downloadSpeed');
        speedElement.textContent = '等待下载中...';
    } catch (error) {
        console.error('获取系统信息失败:', error);
    }
}

async function openCacheFolder() {
    // 打开缓存文件夹
    try {
        const response = await axios.post('/api/open-cache');
        if (response.data.success) {
            showToast('✅ 缓存文件夹已打开', 'success');
        }
    } catch (error) {
        console.error('打开缓存文件夹失败:', error);
        showToast('❌ 无法打开缓存文件夹', 'error');
    }
}
