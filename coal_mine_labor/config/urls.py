"""
项目 URL 路由配置

包含：
- 管理后台 `admin/`
- JWT 令牌获取与刷新接口
- 各应用的 `api/` 子路由
"""
"""
项目 URL 路由配置（包含 Swagger/OpenAPI 文档）
"""
from django.contrib import admin
from django.urls import path, include, re_path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from rest_framework import permissions

# drf-yasg 用于生成 Swagger/OpenAPI 文档
from drf_yasg.views import get_schema_view
from drf_yasg import openapi


schema_view = get_schema_view(
    openapi.Info(
        title="焦煤劳动用工 API",
        default_version='v1',
        description="API 文档（Swagger / OpenAPI）",
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)


urlpatterns = [
    # Django 管理后台
    path('admin/', admin.site.urls),

    # JWT 登录接口：返回 access/refresh token
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # 各子系统 API（遵循 RESTful 约定）
    path('api/', include('apps.base.urls')),
    path('api/', include('apps.visualization.urls')),
    path('api/', include('apps.warning.urls')),
    path('api/', include('apps.integration.urls')),
    path('api/', include('apps.dynamic_control.urls')),

    # Swagger / OpenAPI 文档
    re_path(r'^swagger(?P<format>\.json|\.yaml)$', schema_view.without_ui(cache_timeout=0), name='schema-json'),
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
    # 简单前端页面示例：告警面板
    path('alerts/', lambda request: __import__('django.shortcuts', fromlist=['render']).render(request, 'alerts_panel.html')),
]
