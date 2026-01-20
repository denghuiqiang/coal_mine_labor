from rest_framework import serializers
from .models import Organization, Position, StaffingStandard, Equipment


class OrganizationSerializer(serializers.ModelSerializer):
    """Organization 的序列化器，用于 API 输入/输出转换。"""

    class Meta:
        model = Organization
        fields = '__all__'


class PositionSerializer(serializers.ModelSerializer):
    """Position 的序列化器。"""

    class Meta:
        model = Position
        fields = '__all__'


class StaffingStandardSerializer(serializers.ModelSerializer):
    """StaffingStandard 的序列化器。"""

    class Meta:
        model = StaffingStandard
        fields = '__all__'


class EquipmentSerializer(serializers.ModelSerializer):
    """Equipment 的序列化器。"""

    class Meta:
        model = Equipment
        fields = '__all__'


class EmployeeSerializer(serializers.ModelSerializer):
    """Employee 的序列化器（用于证书到期示例）。"""

    class Meta:
        model = __import__('apps.base.models', fromlist=['Employee']).Employee
        fields = '__all__'
