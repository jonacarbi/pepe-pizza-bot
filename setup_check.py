#!/usr/bin/env python3
"""
Quick setup and test script for Pepe Pizza Bot.

This script helps verify the installation and configuration.
"""

import sys
import subprocess
import importlib
from pathlib import Path


def check_python_version():
    """Check if Python version is 3.10+"""
    if sys.version_info < (3, 10):
        print("❌ Python 3.10+ required. You have:", sys.version)
        return False
    print("✅ Python version:", sys.version.split()[0])
    return True


def check_dependencies():
    """Check if required dependencies are installed"""
    required_packages = [
        'telegram',
        'aiohttp',
    ]
    
    missing = []
    for package in required_packages:
        try:
            importlib.import_module(package)
            print(f"✅ {package} is installed")
        except ImportError:
            missing.append(package)
            print(f"❌ {package} is missing")
    
    if missing:
        print("\n📦 To install missing dependencies:")
        print("pip install -r requirements.txt")
        return False
    
    return True


def check_config():
    """Check bot configuration"""
    try:
        from config import TELEGRAM_BOT_TOKEN
        
        if TELEGRAM_BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
            print("❌ Please set your Telegram bot token")
            print("   Get one from @BotFather on Telegram")
            print("   Set TELEGRAM_BOT_TOKEN environment variable")
            return False
        
        if len(TELEGRAM_BOT_TOKEN) < 40:
            print("⚠️  Bot token looks too short, please verify")
            return False
            
        print("✅ Bot token is configured")
        return True
        
    except ImportError:
        print("❌ Could not import config.py")
        return False


def check_files():
    """Check if all required files exist"""
    required_files = [
        'main.py',
        'config.py',
        'requirements.txt',
        'bot/__init__.py',
        'bot/handlers.py',
        'bot/assets.py',
        'bot/tokenscan.py'
    ]
    
    missing = []
    for file_path in required_files:
        if Path(file_path).exists():
            print(f"✅ {file_path}")
        else:
            missing.append(file_path)
            print(f"❌ {file_path} missing")
    
    return len(missing) == 0


def main():
    """Run all checks"""
    print("🍕 Pepe Pizza Bot Setup Check")
    print("=" * 40)
    
    checks = [
        ("Python Version", check_python_version),
        ("Required Files", check_files),
        ("Dependencies", check_dependencies),
        ("Configuration", check_config),
    ]
    
    all_passed = True
    for name, check_func in checks:
        print(f"\n{name}:")
        if not check_func():
            all_passed = False
    
    print("\n" + "=" * 40)
    if all_passed:
        print("🎉 All checks passed! Ready to run the bot:")
        print("   python main.py")
    else:
        print("⚠️  Some checks failed. Please fix the issues above.")
        
    print("\n📚 For help, see README.md")


if __name__ == "__main__":
    main()