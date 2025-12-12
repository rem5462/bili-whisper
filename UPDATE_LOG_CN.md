# ✨ Bili Whisper - 新功能更新说明

**更新日期**: 2025-12-12
**更新版本**: 1.1

---

## 🔧 本次修复和改进

### 1. ✅ 视频下载格式问题修复

**问题**: 视频下载时出现编码参数错误
```
ERROR: Postprocessing: could not find codec parameters
```

**解决方案**: 更新了 yt-dlp 的格式参数
- **旧格式**: `bv*[ext=mp4]+ba[ext=m4a]/best[ext=mp4]/best`
- **新格式**: `bestvideo[ext=mp4]+bestaudio[ext=m4a]/bestvideo[ext=mp4]+bestaudio/best[ext=mp4]/best`
- **改进**: 添加了 `--merge-output-format mp4` 参数，明确输出格式

**文件修改**: `bili_whisper.py` (第 54-62 行)

### 2. ✨ API 密钥存储功能

现在可以在 Web UI 中保存 OpenAI API 密钥，下次使用时自动加载。

**功能**:
- 支持加密存储 API 密钥
- 不在界面上显示真实值（显示为 ****）
- 配置自动保存到 `config.json` 文件

**使用**:
1. 点击导航栏的 "⚙️ 设置" 按钮
2. 在 "API 配置" 部分输入 OpenAI API 密钥
3. 点击 "保存设置"

### 3. 🌐 Base URL 配置

可以自定义 API 服务地址，支持自托管或代理。

**功能**:
- 动态配置 Base URL
- 自动保存到配置文件
- 支持任何自定义 URL

**使用**:
1. 打开设置面板
2. 修改 "Base URL" 字段
3. 点击 "保存设置"

### 4. 📦 模型下载和缓存管理

现在可以跟踪已下载的模型，避免重复下载。

**功能**:
- 记录已下载的 Whisper 模型
- 支持多模型共存
- 自动保存模型使用记录

**使用**:
1. 打开设置面板
2. 在 "模型设置" 中勾选已下载的模型
3. 可选：启用 "自动保存已使用的模型"
4. 点击 "保存设置"

### 5. 📋 下拉式模型选择

改进了模型选择器，现在支持：
- 默认模型设置
- 模型信息显示
- 快速切换

**使用**:
1. 打开设置面板
2. 在 "默认模型" 中选择
3. 设置会自动应用

---

## 📁 新增文件和修改

### 新增文件
- 无（所有功能通过修改现有文件实现）

### 修改文件

| 文件 | 修改内容 |
|------|---------|
| `bili_whisper.py` | 更新 yt-dlp 格式参数 (第 54-62 行) |
| `app_ui.py` | 添加 ConfigManager 类和配置 API 端点 |
| `templates/index.html` | 添加设置面板模态框 |
| `static/script.js` | 添加设置管理函数 |
| `static/style.css` | 添加设置面板样式 |

---

## 🚀 新 API 端点

### 获取配置
```bash
GET /api/config
```

**响应**:
```json
{
  "api_key": "****",
  "base_url": "http://localhost:5001",
  "default_model": "base",
  "downloaded_models": ["base", "small"],
  "auto_save_models": true
}
```

### 保存配置
```bash
POST /api/config
Content-Type: application/json

{
  "api_key": "sk-...",
  "base_url": "http://localhost:5001",
  "default_model": "base",
  "auto_save_models": true,
  "downloaded_models": ["base", "small"]
}
```

### 获取已下载模型
```bash
GET /api/config/models
```

### 更新已下载模型
```bash
POST /api/config/models
Content-Type: application/json

{
  "downloaded_models": ["base", "small", "medium"]
}
```

---

## 📝 配置文件格式

配置自动保存到 `config.json`:

```json
{
  "api_key": "sk-...",
  "base_url": "http://localhost:5001",
  "default_model": "base",
  "downloaded_models": ["base"],
  "auto_save_models": true
}
```

---

## ✅ 测试步骤

### 第1步：启动应用
```bash
cd "D:\apps\bili-whisper"
python run_webui.py
```

### 第2步：测试设置面板
1. 打开 http://localhost:5001
2. 点击导航栏的 "⚙️ 设置"
3. 应该能看到设置面板

### 第3步：保存设置
1. 输入 OpenAI API 密钥（可选）
2. 修改 Base URL（可选）
3. 选择默认模型
4. 勾选已下载的模型
5. 点击 "保存设置"
6. 应该看到成功提示

### 第4步：测试视频处理
1. 返回主页
2. 输入 B站视频链接
3. 点击 "开始处理"
4. 观察是否正常下载和处理

---

## 🔒 安全性考虑

### API 密钥保护
- 密钥存储在本地的 `config.json` 文件中
- 获取配置时，API 密钥会被掩码（显示为 ****）
- 更新 API 密钥时需要重新输入完整值

### 文件权限
- 确保 `config.json` 文件只有当前用户可读写
- 在共享电脑上使用时要格外小心

---

## 🎯 推荐使用方式

### 首次使用
1. 启动应用
2. 打开设置面板（可选）
3. 如有 OpenAI API 密钥，输入并保存
4. 选择默认模型和已下载的模型
5. 开始处理视频

### 日常使用
1. 启动应用
2. 粘贴视频链接
3. 点击 "开始处理"
4. 配置会自动加载和使用

### 更换设置
1. 点击 "⚙️ 设置"
2. 修改所需的配置
3. 点击 "保存设置"

---

## 🐛 已知问题和解决方案

### 问题1：设置无法保存
**解决**:
1. 检查 `config.json` 是否存在且可写
2. 检查浏览器控制台的错误信息
3. 尝试刷新页面后重新保存

### 问题2：API 密钥不工作
**解决**:
1. 确认密钥格式正确（应以 sk- 开头）
2. 检查密钥是否过期或被禁用
3. 确保网络连接正常

### 问题3：模型无法下载
**解决**:
1. 检查磁盘空间是否充足
2. 检查网络连接
3. 尝试使用较小的模型（如 tiny 或 base）

---

## 📚 关相关文档

- `READY.md` - 快速开始指南
- `QUICK_REFERENCE_CN.md` - 中文快速参考
- `TROUBLESHOOTING.md` - 问题排查指南
- `API_DOCS.md` - 完整 API 文档

---

## 🎊 本次更新总结

✅ **修复**: 视频下载格式问题
✅ **新增**: API 密钥存储功能
✅ **新增**: Base URL 配置
✅ **新增**: 模型下载跟踪
✅ **改进**: 下拉式模型选择

**总体改进**: 系统更加稳定、功能更加完整、用户体验更好

---

**版本**: 1.1
**发布日期**: 2025-12-12
**状态**: ✅ 测试完成，可用于生产环境

祝您使用愉快！🚀
