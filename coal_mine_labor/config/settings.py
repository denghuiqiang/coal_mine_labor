"""
Django 全局配置（简化版）

注意：此文件为项目示例配置，生产环境应替换 `SECRET_KEY`、关闭 `DEBUG`、配置数据库及安全策略。
"""
import os
from pathlib import Path


# 项目根目录
BASE_DIR = Path(__file__).resolve().parent.parent

# TODO: 生产环境请替换为安全的密钥
SECRET_KEY = 'change-me'
# 开发模式下启用调试信息
DEBUG = True
# 允许主机（可在生产按需收紧）
ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'rest_framework',
    'corsheaders',
    'apps.base',
    'apps.visualization',
    'apps.warning',
    'apps.integration',
    'core',
    'apps.dynamic_control',
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

# 数据库配置（开发使用 SQLite，生产可迁移至 PostgreSQL/MySQL）
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = []

LANGUAGE_CODE = 'zh-hans'
TIME_ZONE = 'Asia/Shanghai'
USE_I18N = True
USE_L10N = True
USE_TZ = True

# 静态文件
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'static'

# Django REST Framework 配置：此处启用了 SimpleJWT 作为认证后端
REST_FRAMEWORK = {
    # 默认允许任何访问（开发方便），生产请配置权限策略
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.AllowAny',
    ],
    # 使用 JWT 认证
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ],
}

from datetime import timedelta

# SimpleJWT 配置示例：访问令牌和刷新令牌的有效期
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=60),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=1),
    'AUTH_HEADER_TYPES': ('Bearer',),
}

# 邮件/通知配置（开发模式默认输出到控制台）。
# 在生产环境中，替换为 SMTP 后端并配置以下项：
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
DEFAULT_FROM_EMAIL = 'no-reply@example.com'
# Example SMTP settings (uncomment and configure for production):
# EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
# EMAIL_HOST = 'smtp.example.com'
# EMAIL_PORT = 587
# EMAIL_HOST_USER = 'smtp-user'
# EMAIL_HOST_PASSWORD = 'smtp-password'
# EMAIL_USE_TLS = True

# CORS 配置（开发使用宽松策略，生产请按需收紧）
# 开发时允许所有来源访问 API
CORS_ALLOW_ALL_ORIGINS = True
# 或者指定白名单，例如：
# CORS_ALLOWED_ORIGINS = [
#     'http://localhost:3000',
#     'http://127.0.0.1:3000',
# ]
