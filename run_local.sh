#!/usr/bin/env bash
## 本地启动脚本（Unix / macOS / WSL）
## 用法：在项目根目录运行 `./run_local.sh`。

if [ ! -d "venv" ]; then
  python3 -m venv venv
fi

# 激活虚拟环境
source venv/bin/activate

# 安装依赖并运行数据库迁移
pip install -r requirements.txt
cd coal_mine_labor || exit
python manage.py migrate
echo "You may now create a superuser with: python manage.py createsuperuser"

# 启动开发服务器（仅用于开发演示）
python manage.py runserver 0.0.0.0:8000
