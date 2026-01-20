#!/usr/bin/env python
"""
管理脚本入口：
用于在开发环境中运行 Django 管理命令（如 runserver、migrate 等）。
在命令行执行 `python manage.py <command>` 时会进入此文件。
"""
import os
import sys


def main():
    """主入口函数：设置 Django 配置模块并执行命令行命令。"""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError:
        # 在没有安装 Django 时抛出异常
        raise
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
