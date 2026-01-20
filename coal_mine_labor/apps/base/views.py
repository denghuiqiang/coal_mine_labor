from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Organization, Position, StaffingStandard, Equipment
from .serializers import (
    OrganizationSerializer,
    PositionSerializer,
    StaffingStandardSerializer,
    EquipmentSerializer,
)
from .serializers import EmployeeSerializer

from core.permissions import RolePermission


class OrganizationViewSet(viewsets.ModelViewSet):
    """组织架构视图集：提供增删改查（CRUD）接口。

    返回 JSON 格式的数据，遵循 DRF 的默认行为。
    """
    queryset = Organization.objects.all()
    serializer_class = OrganizationSerializer
    # 示例：仅允许属于 'Admin' 组的用户访问（超级用户也可）
    permission_classes = [IsAuthenticated, RolePermission]
    required_groups = ['Admin']


class PositionViewSet(viewsets.ModelViewSet):
    """岗位视图集：用于岗位管理的 CRUD API。"""
    queryset = Position.objects.all()
    serializer_class = PositionSerializer
    # 示例：HR 或 Admin 可以访问岗位管理接口
    permission_classes = [IsAuthenticated, RolePermission]
    required_groups = ['HR', 'Admin']


class StaffingStandardViewSet(viewsets.ModelViewSet):
    """定员标准视图集：管理岗位定员的增删改查。"""
    queryset = StaffingStandard.objects.all()
    serializer_class = StaffingStandardSerializer


class EquipmentViewSet(viewsets.ModelViewSet):
    """设备视图集：管理设备信息。"""
    queryset = Equipment.objects.all()
    serializer_class = EquipmentSerializer


class EmployeeViewSet(viewsets.ModelViewSet):
    """员工视图集：用于管理员查看/管理员工及其证书信息。"""
    queryset = __import__('apps.base.models', fromlist=['Employee']).Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [IsAuthenticated, RolePermission]
    required_groups = ['HR', 'Admin']
