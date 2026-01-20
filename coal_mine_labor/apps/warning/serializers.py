from rest_framework import serializers
from .models import AlertRecord


class AlertRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = AlertRecord
        fields = ['id', 'alert_type', 'severity', 'department_id', 'details', 'trigger_time', 'status', 'resolution']


from .models import AlertRule


class AlertRuleSerializer(serializers.ModelSerializer):
    class Meta:
        model = AlertRule
        fields = ['id', 'alert_type', 'threshold', 'check_frequency', 'is_active', 'notification_settings']
from rest_framework import serializers
from .models import AlertRule, AlertRecord


class AlertRuleSerializer(serializers.ModelSerializer):
    """AlertRule 的序列化器，用于规则的创建/更新/展示。"""

    class Meta:
        model = AlertRule
        fields = '__all__'


class AlertRecordSerializer(serializers.ModelSerializer):
    """AlertRecord 的序列化器，用于展示预警记录和处理更新。"""

    class Meta:
        model = AlertRecord
        fields = '__all__'
