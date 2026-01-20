
from django.db import models


class AlertRule(models.Model):
    """
    预警规则模型：用于定义触发预警的规则。

    字段示例：
    - alert_type: 规则的类型或名称
    - threshold: 触发阈值（具体含义根据规则而定）
    - check_frequency: 检查频率（秒）
    - is_active: 是否启用规则
    - notification_settings: JSON 格式的通知配置（例如：通知渠道、接收人）
    """
    alert_type = models.CharField(max_length=200)
    threshold = models.FloatField(default=0)
    check_frequency = models.IntegerField(default=60)
    is_active = models.BooleanField(default=True)
    notification_settings = models.JSONField(default=dict, blank=True)


class AlertRecord(models.Model):
    """
    预警记录：当规则触发时生成一条记录，供审核与跟踪使用。

    - severity: 严重程度（low/medium/high）
    - trigger_time: 触发时间（自动填写）
    - status: 当前处理状态（active/assigned/resolved 等）
    """
    alert_type = models.CharField(max_length=200)
    severity = models.CharField(max_length=50, blank=True)
    department_id = models.IntegerField(null=True, blank=True)
    details = models.TextField(blank=True)
    trigger_time = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50, default='active')
    resolution = models.TextField(blank=True)
