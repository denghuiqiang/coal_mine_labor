# 焦煤公司可视化劳动用工管理系统（骨架）

这是根据需求文档创建的项目骨架，包含一个最小可运行的 Django 后端和前端项目结构。用于进一步开发与扩展。

快速开始（开发环境）：

1. 创建虚拟环境并安装依赖：

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

2. 运行迁移并启动开发服务器：

```bash
cd coal_mine_labor
python manage.py migrate
python manage.py runserver
```

3. 前端：进入 `frontend` 目录，按需安装依赖并启动。

本地（Windows）快速部署：

1. 在项目根目录打开 PowerShell，创建并激活虚拟环境：

```powershell
python -m venv venv
venv\Scripts\Activate.ps1
```

2. 安装依赖并运行迁移：

```powershell
pip install -r requirements.txt
cd coal_mine_labor
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver 0.0.0.0:8000
```

可选（Linux/macOS）：使用 `run_local.sh` 脚本。

脚本位置：`run_local.ps1`（Windows PowerShell），`run_local.sh`（Unix）。

邮件与通知测试
-----------------

开发环境默认使用控制台邮件后端（在 `config/settings.py` 中配置）。发送的邮件会输出到控制台。要测试邮件发送：

1. 使用 `send_test_email` 管理命令发送测试邮件：

```powershell
cd coal_mine_labor
venv\Scripts\Activate.ps1
python manage.py send_test_email --to ops@example.com --subject "测试邮件" --message "这是来自本地开发环境的测试邮件"
```

2. 若需使用真实 SMTP，请在 `config/settings.py` 中取消注释并配置以下设置：

```py
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.example.com'
EMAIL_PORT = 587
EMAIL_HOST_USER = 'smtp-user'
EMAIL_HOST_PASSWORD = 'smtp-password'
EMAIL_USE_TLS = True
DEFAULT_FROM_EMAIL = 'no-reply@example.com'
```

3. 配置完 SMTP 后，重复第 1 步以发送真实邮件进行验证。

告警通知扩展说明
------------------

`apps/warning/notifications.py` 提供了多种通知适配器：

- `notify_via_email`：通过 Django 邮件后端发送邮件（读取 `notification_settings.recipients`）。
- `notify_via_dingtalk`：钉钉占位器（需实现 HTTP 调用与签名）。
- `notify_via_wechat`：企业微信占位器（需实现 HTTP 调用与凭证管理）。

后续建议：实现钉钉/企业微信适配器并在 `AlertRule.notification_settings` 中配置相应凭证与接收者。

CORS 限制（生产建议）
---------------------

当前开发配置在 `config/settings.py` 中使用 `CORS_ALLOW_ALL_ORIGINS = True` 以便本地调试。上线时请不要使用宽松策略，而应明确指定允许访问的前端域名，例如：

```py
# 仅允许本地开发端口和生产前端域名访问 API
CORS_ALLOWED_ORIGINS = [
	'http://localhost:3000',
	'http://127.0.0.1:3000',
	'https://your-frontend.example.com',
]
```

或者从环境变量中读取以便在不同环境使用不同白名单：

```py
import os
CORS_ALLOWED_ORIGINS = os.environ.get('CORS_ALLOWED_ORIGINS', '').split(',') if os.environ.get('CORS_ALLOWED_ORIGINS') else []
```

修改配置后重启 Django 服务以使更改生效。

在页面内登录并处理告警
----------------------

在 `alerts/` 页面新增了一个简单登录表单，页面会将通过 `/api/token/` 获取到的 `access` token 存入 `localStorage`，并在后续对有权限的 API（例如 `PUT /api/alerts/records/{id}/resolve/`）调用时自动附带 `Authorization: Bearer <token>` 头。使用步骤：

```powershell
# 打开本地开发服务器并访问
python manage.py runserver
# 浏览器打开：http://localhost:8000/alerts/
# 在页面上输入用户名/密码（例如之前创建的 superuser），点击“登录”后即可处理告警
```

注意：页面仅为示例演示用途。生产环境应使用更完善的前端架构并妥善管理令牌（例如短期 token、刷新机制、HttpOnly cookie 等）。

Token 刷新说明
----------------

页面示例实现了一个基础的刷新机制：当通过 `/api/token/` 登录后，页面会保存 `access` 到 `localStorage` 供请求使用，并保存 `refresh` token（若后端返回）。页面会每 14 分钟尝试调用 `/api/token/refresh/` 更新 `access`，并在发生 401 时尝试一次刷新并重试原始请求。

该实现仅用于开发/示例演示；生产环境应使用更安全的存储（例如 HttpOnly cookie）和完善的刷新/过期策略。
