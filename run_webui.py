#!/usr/bin/env python3
"""
Bili Whisper Web UI 启动脚本
"""

import os
import sys
import webbrowser
from pathlib import Path

def check_dependencies():
    """检查依赖"""
    print("检查依赖...")

    required = ['flask', 'flask_cors', 'werkzeug']
    missing = []

    for package in required:
        try:
            __import__(package)
            print(f"  ✓ {package}")
        except ImportError:
            print(f"  ✗ {package}")
            missing.append(package)

    if missing:
        print(f"\n缺少依赖: {', '.join(missing)}")
        print(f"请运行: pip install {' '.join(missing)}")
        return False

    return True


def check_templates_static():
    """检查模板和静态文件"""
    print("\n检查文件结构...")

    # 获取当前脚本所在目录
    script_dir = Path(__file__).parent.resolve()

    files = {
        'templates/index.html': '主页',
        'templates/about.html': '关于页面',
        'static/style.css': '样式表',
        'static/script.js': 'JavaScript脚本',
        'bili_whisper.py': '核心库'
    }

    all_exist = True
    for file, desc in files.items():
        file_path = script_dir / file
        if file_path.exists():
            print(f"  ✓ {file} ({desc})")
        else:
            print(f"  ✗ {file} ({desc}) - 缺失!")
            all_exist = False

    return all_exist


def print_banner():
    """打印欢迎信息"""
    print("""
    ╔════════════════════════════════════════════════════════════╗
    ║                                                            ║
    ║          🎬 Bili Whisper Web UI                           ║
    ║       B站视频快速总结 - 现代化Web界面                     ║
    ║                                                            ║
    ╚════════════════════════════════════════════════════════════╝
    """)


def main():
    """主函数"""
    # 改变工作目录到脚本所在目录
    script_dir = Path(__file__).parent.resolve()
    os.chdir(script_dir)

    print_banner()

    # 检查依赖
    if not check_dependencies():
        sys.exit(1)

    # 检查文件
    if not check_templates_static():
        sys.exit(1)

    print("\n" + "="*60)
    print("✅ 所有检查通过! 正在启动Web服务...")
    print("="*60)

    # 启动信息
    print("\n📍 服务地址: http://localhost:5001")
    print("📱 访问主页: http://localhost:5001/")
    print("ℹ️  关于页面: http://localhost:5001/about")
    print("\n💡 提示:")
    print("   - 按 Ctrl+C 停止服务")
    print("   - 如果浏览器未自动打开，请手动访问上面的地址")
    print(f"\n📂 工作目录: {os.getcwd()}")
    print("="*60 + "\n")

    try:
        # 尝试自动打开浏览器
        print("正在打开浏览器...")
        webbrowser.open('http://localhost:5001')
    except:
        print("无法自动打开浏览器，请手动访问 http://localhost:5001")

    # 启动Flask应用
    try:
        from app_ui import app
        print("🚀 Flask服务已启动！\n")
        app.run(debug=True, host='0.0.0.0', port=5001, use_reloader=True)
    except ImportError as e:
        print(f"❌ 无法导入app_ui模块: {e}")
        print("请确保:")
        print("  1. 在bili-whisper目录下运行此脚本")
        print("  2. app_ui.py文件存在")
        sys.exit(1)
    except Exception as e:
        print(f"❌ 启动失败: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == '__main__':
    main()
