# Windows PowerShell 本地启动脚本（示例）
# 用法：在项目根目录运行 `.
un_local.ps1`，用于快速创建虚拟环境、安装依赖并启动开发服务器。

if (-not (Test-Path -Path venv)) {
    python -m venv venv
}

# 激活虚拟环境（PowerShell）
venv\Scripts\Activate.ps1

# 安装依赖并运行迁移
pip install -r requirements.txt
cd coal_mine_labor
python manage.py migrate
Write-Host "You may now create a superuser with: python manage.py createsuperuser"

# 启动开发服务器，监听所有地址（开发模式）
python manage.py runserver 0.0.0.0:8000
