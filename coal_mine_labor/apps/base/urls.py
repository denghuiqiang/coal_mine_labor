from django.urls import path, include
from rest_framework import routers
from .views import (
    OrganizationViewSet,
    PositionViewSet,
    StaffingStandardViewSet,
    EquipmentViewSet,
    EmployeeViewSet,
)

# 使用 DefaultRouter 自动生成 RESTful 路由（列表、详情、创建、更新、删除）
router = routers.DefaultRouter()
router.register(r'organizations', OrganizationViewSet)
router.register(r'positions', PositionViewSet)
router.register(r'staffing-standards', StaffingStandardViewSet)
router.register(r'equipment', EquipmentViewSet)
router.register(r'employees', EmployeeViewSet)

urlpatterns = [
    # 将 router 生成的路由包含进来，例如 /api/organizations/ 等
    path('', include(router.urls)),
]
