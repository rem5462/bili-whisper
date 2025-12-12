# 🔧 Web UI 依赖安装指南

## 问题诊断

当前错误: `[WinError 2] 系统找不到指定的文件`

原因: 缺少必要的Python依赖 (特别是 `yt-dlp`)

## ✅ 解决方案

### 步骤1: 安装所有依赖

```bash
# 进入项目目录
cd /d/apps/bili-whisper

# 安装所有依赖 (推荐)
pip install -r requirements.txt

# 或分步安装 (如果上面命令失败)
pip install flask flask-cors
pip install yt-dlp
pip install openai-whisper
pip install torch torchaudio
pip install pydub requests python-dotenv click rich
```

### 步骤2: 验证安装

```bash
# 检查yt-dlp
python -m yt_dlp --version

# 检查Whisper
python -c "import whisper; print('Whisper已安装')"

# 检查Flask
python -c "import flask; print('Flask已安装')"

# 检查FFmpeg
ffmpeg -version
```

### 步骤3: 如果仍有问题

#### Windows用户 (推荐用Chocolatey)

```bash
# 1. 以管理员身份打开PowerShell或CMD

# 2. 安装Chocolatey (如果未安装)
# https://chocolatey.org/install

# 3. 安装FFmpeg
choco install ffmpeg

# 4. 验证
ffmpeg -version
```

#### 或使用Scoop (Windows)

```bash
# 1. 安装Scoop (如果未安装)
iwr -useb get.scoop.sh | iex

# 2. 安装FFmpeg
scoop install ffmpeg

# 3. 验证
ffmpeg -version
```

#### Linux用户

```bash
# Ubuntu/Debian
sudo apt-get update
sudo apt-get install ffmpeg python3-pip

# CentOS/RHEL
sudo yum install ffmpeg python3-pip
```

#### macOS用户

```bash
# 使用Homebrew
brew install ffmpeg python3
```

## 💡 常见问题

### Q: pip install 很慢?

A: 使用清华大学的镜像源:

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

或其他镜像:

```bash
# 阿里云
pip install -r requirements.txt -i https://mirrors.aliyun.com/pypi/simple/

# 官方
pip install -r requirements.txt -i https://pypi.org/simple
```

### Q: yt-dlp 安装后还是找不到?

A: 手动指定完整路径:

```bash
# 查找yt-dlp位置
python -m yt_dlp --version

# 如果报错，使用以下方式安装
python -m pip install --upgrade yt-dlp
```

### Q: FFmpeg安装在"C:\ffmpeg"但系统找不到?

A: 添加到系统PATH:

1. 打开"环境变量"设置
2. 编辑系统PATH变量
3. 添加 `C:\ffmpeg\bin`
4. 重启PowerShell/CMD
5. 验证: `ffmpeg -version`

## 🚀 完整安装步骤

按照以下顺序执行:

### 第1步: 更新pip

```bash
python -m pip install --upgrade pip
```

### 第2步: 安装系统依赖

**Windows:**
```bash
choco install ffmpeg  # 需要Chocolatey
# 或手动下载安装: https://ffmpeg.org/download.html
```

**Mac:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt-get install ffmpeg
```

### 第3步: 安装Python依赖

```bash
cd /d/apps/bili-whisper
pip install -r requirements.txt
```

### 第4步: 验证安装

```bash
python -c "
import sys
import subprocess

print('验证依赖...')

# 检查Python版本
print(f'✓ Python {sys.version}')

# 检查FFmpeg
try:
    result = subprocess.run(['ffmpeg', '-version'], capture_output=True, text=True)
    print('✓ FFmpeg已安装')
except:
    print('✗ FFmpeg未找到')

# 检查Python包
packages = ['flask', 'yt_dlp', 'whisper', 'torch']
for pkg in packages:
    try:
        __import__(pkg)
        print(f'✓ {pkg}已安装')
    except ImportError:
        print(f'✗ {pkg}未安装')
"
```

### 第5步: 重新启动Web UI

```bash
cd /d/apps/bili-whisper
python run_webui.py
```

## 📋 requirements.txt 详解

```
yt-dlp>=2023.12.30          # B站视频下载
openai-whisper>=20231117    # 语音识别
torch>=2.0.0                # 深度学习框架
torchaudio>=2.0.0           # 音频处理
pydub>=0.25.1               # 音频转换
requests>=2.31.0            # HTTP请求
python-dotenv>=1.0.0        # 环境变量
click>=8.1.7                # 命令行工具
rich>=13.7.0                # 彩色输出
flask>=2.3.0                # Web框架
flask-cors>=4.0.0           # 跨域支持
```

## ✅ 安装完成检查清单

- [ ] FFmpeg已安装并在PATH中
- [ ] pip已更新到最新版本
- [ ] yt-dlp已安装
- [ ] Whisper已安装
- [ ] Flask已安装
- [ ] 所有其他依赖已安装
- [ ] Web UI能成功启动
- [ ] 能访问http://localhost:5000

## 🆘 如果还有问题

1. 删除旧的依赖:
```bash
pip uninstall -r requirements.txt -y
```

2. 清空pip缓存:
```bash
pip cache purge
```

3. 重新安装:
```bash
pip install -r requirements.txt
```

4. 检查错误日志:
```bash
python run_webui.py 2>&1 | tee error.log
```

5. 上传error.log获取帮助

---

按照以上步骤，你应该能解决所有依赖问题！
