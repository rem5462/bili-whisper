#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bili Whisper - Complete System Validation Script
Verifies all components are correctly configured and ready to run
"""

import os
import sys
import subprocess
from pathlib import Path

# Fix Windows console encoding issue
if sys.platform == 'win32':
    os.system('chcp 65001 > nul 2>&1')
    sys.stdout.reconfigure(encoding='utf-8')


def print_section(title):
    """Print a formatted section header"""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")


def check_mark(text):
    """Print a success message"""
    print(f"  ✓ {text}")


def x_mark(text):
    """Print a failure message"""
    print(f"  ✗ {text}")


def check_file_exists(filepath, description):
    """Check if a file exists"""
    path = Path(filepath)
    if path.exists():
        check_mark(f"{description}: {filepath}")
        return True
    else:
        x_mark(f"{description}: {filepath}")
        return False


def check_python_package(package_name, pip_name=None):
    """Check if a Python package is installed"""
    if pip_name is None:
        pip_name = package_name

    try:
        __import__(package_name)
        check_mark(f"Python package: {pip_name}")
        return True
    except ImportError:
        x_mark(f"Python package: {pip_name} (not installed)")
        return False


def check_command_exists(cmd, description):
    """Check if a system command is available"""
    try:
        result = subprocess.run(
            [cmd, "--version"],
            capture_output=True,
            text=True,
            timeout=15  # Increased from 5 to 15 seconds for slower systems
        )
        if result.returncode == 0:
            check_mark(f"{description}: {cmd}")
            return True
        else:
            # FFmpeg might return non-zero but still work, check if output exists
            if cmd == "ffmpeg" and (result.stdout or result.stderr):
                check_mark(f"{description}: {cmd}")
                return True
            x_mark(f"{description}: {cmd} (not working)")
            return False
    except (FileNotFoundError, subprocess.TimeoutExpired):
        x_mark(f"{description}: {cmd} (not found)")
        return False


def main():
    """Main validation function"""
    print("\n")
    print("╔" + "="*58 + "╗")
    print("║" + " "*58 + "║")
    print("║" + "  Bili Whisper - System Validation".center(58) + "║")
    print("║" + "  Complete Component Verification".center(58) + "║")
    print("║" + " "*58 + "║")
    print("╚" + "="*58 + "╝")

    all_passed = True

    # Get base directory
    script_dir = Path(__file__).parent.resolve()
    os.chdir(script_dir)

    # =========================
    # 1. FILE STRUCTURE CHECKS
    # =========================
    print_section("1. FILE STRUCTURE")

    files_to_check = [
        ("bili_whisper.py", "Main library"),
        ("app_ui.py", "Flask web application"),
        ("run_webui.py", "Startup script"),
        ("install_dependencies.py", "Dependency installer"),
        ("requirements.txt", "Python dependencies"),
        ("templates/index.html", "Main web page"),
        ("templates/about.html", "About page"),
        ("static/style.css", "CSS styling"),
        ("static/script.js", "JavaScript code"),
        ("outputs", "Output directory"),
    ]

    for filepath, description in files_to_check:
        if not check_file_exists(filepath, description):
            all_passed = False

    # =========================
    # 2. PYTHON PACKAGES
    # =========================
    print_section("2. PYTHON PACKAGES")

    packages = [
        ("flask", "Flask"),
        ("flask_cors", "Flask-CORS"),
        ("werkzeug", "Werkzeug"),
        ("requests", "Requests"),
        ("yt_dlp", "yt-dlp"),
    ]

    for package, name in packages:
        if not check_python_package(package, name):
            all_passed = False

    # =========================
    # 3. SYSTEM COMMANDS
    # =========================
    print_section("3. SYSTEM COMMANDS")

    commands = [
        ("ffmpeg", "FFmpeg"),
        ("python", "Python"),
    ]

    for cmd, description in commands:
        if not check_command_exists(cmd, description):
            all_passed = False

    # =========================
    # 4. WHISPER & TORCH
    # =========================
    print_section("4. WHISPER & TORCH")

    whisper_ok = check_python_package("whisper", "OpenAI Whisper")
    torch_ok = check_python_package("torch", "PyTorch")

    if not whisper_ok or not torch_ok:
        all_passed = False

    # Try to check if CUDA is available
    try:
        import torch
        cuda_available = torch.cuda.is_available()
        cuda_version = torch.version.cuda if cuda_available else "N/A"

        if cuda_available:
            check_mark(f"CUDA GPU: Available (version {cuda_version})")
        else:
            x_mark("CUDA GPU: Not available (will use CPU)")
    except:
        x_mark("Could not check CUDA status")

    # =========================
    # 5. FILE CONTENT CHECKS
    # =========================
    print_section("5. FILE CONFIGURATION")

    # Check bili_whisper.py format string
    try:
        with open("bili_whisper.py", "r", encoding="utf-8") as f:
            content = f.read()
            if "bv*[ext=mp4]+ba[ext=m4a]/best[ext=mp4]/best" in content:
                check_mark("bili_whisper.py: Correct yt-dlp format parameters")
            else:
                x_mark("bili_whisper.py: May have incorrect format parameters")
                all_passed = False
    except Exception as e:
        x_mark(f"Could not read bili_whisper.py: {e}")
        all_passed = False

    # Check app_ui.py path configuration
    try:
        with open("app_ui.py", "r", encoding="utf-8") as f:
            content = f.read()
            if "Path(__file__).parent.resolve()" in content:
                check_mark("app_ui.py: Uses absolute paths (correct)")
            else:
                x_mark("app_ui.py: May have path configuration issues")
                all_passed = False
    except Exception as e:
        x_mark(f"Could not read app_ui.py: {e}")
        all_passed = False

    # =========================
    # 6. DIRECTORY PERMISSIONS
    # =========================
    print_section("6. DIRECTORY PERMISSIONS")

    dirs_to_check = [
        "outputs",
        "templates",
        "static",
    ]

    for dirname in dirs_to_check:
        try:
            path = Path(dirname)
            if path.is_dir() and os.access(path, os.W_OK):
                check_mark(f"Directory writable: {dirname}")
            else:
                x_mark(f"Directory not writable: {dirname}")
                all_passed = False
        except Exception as e:
            x_mark(f"Could not check {dirname}: {e}")
            all_passed = False

    # =========================
    # 7. DISK SPACE
    # =========================
    print_section("7. SYSTEM RESOURCES")

    try:
        import shutil
        stat = shutil.disk_usage(str(script_dir))
        free_gb = stat.free / (1024**3)
        total_gb = stat.total / (1024**3)

        if free_gb > 2:
            check_mark(f"Disk space: {free_gb:.1f}GB free ({total_gb:.1f}GB total)")
        else:
            x_mark(f"Low disk space: {free_gb:.1f}GB free (need at least 2GB)")
            all_passed = False
    except Exception as e:
        x_mark(f"Could not check disk space: {e}")

    # =========================
    # 8. PORT AVAILABILITY
    # =========================
    print_section("8. PORT AVAILABILITY")

    try:
        import socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex(('127.0.0.1', 5001))
        sock.close()

        if result != 0:
            check_mark("Port 5001: Available for Web UI")
        else:
            x_mark("Port 5001: Already in use (change port in app_ui.py)")
            all_passed = False
    except Exception as e:
        x_mark(f"Could not check port: {e}")

    # =========================
    # SUMMARY
    # =========================
    print_section("VALIDATION SUMMARY")

    if all_passed:
        print("\n  ✅ ALL CHECKS PASSED!")
        print("\n  Your system is ready to run Bili Whisper!")
        print("\n  Next steps:")
        print("    1. python run_webui.py")
        print("    2. Open http://localhost:5001 in browser")
        print("    3. Submit a Bilibili video URL to test")
        return 0
    else:
        print("\n  ⚠️  SOME ISSUES FOUND")
        print("\n  Please fix the issues marked with ✗ above")
        print("\n  For help, see:")
        print("    - TROUBLESHOOTING.md")
        print("    - DEPENDENCIES_INSTALL.md")
        print("    - CURRENT_STATUS.md")
        return 1


if __name__ == "__main__":
    sys.exit(main())
