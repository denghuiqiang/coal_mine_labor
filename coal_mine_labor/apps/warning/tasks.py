from .models import AlertRule, AlertRecord
from django.utils import timezone
from apps.dynamic_control.models import DailyLaborPlan
from . import notifications


def check_alert_rules():
    """
    预警检查任务：

    - 支持多种预警类型。当前实现包含：
      * `staffing_deviation`：当 `DailyLaborPlan.deviation` 超过规则阈值时触发。
    - 对于未知规则类型，保持宽松的默认行为（可扩展）。

    返回：创建的 `AlertRecord` 列表。
    """
    now = timezone.now()
    created = []

    # 遍历启用的规则并按照规则类型处理
    for rule in AlertRule.objects.filter(is_active=True):
        if rule.alert_type == 'staffing_deviation':
            # 阈值含义：当每日用工偏差的绝对值大于 threshold 时触发预警
            threshold = rule.threshold
            # 查询偏差超阈值的 DailyLaborPlan
            q = DailyLaborPlan.objects.filter(deviation__gt=threshold) | DailyLaborPlan.objects.filter(deviation__lt=-threshold)
            for plan in q.all():
                rec = AlertRecord.objects.create(
                    alert_type=rule.alert_type,
                    severity='high' if abs(plan.deviation) > threshold * 2 else 'medium',
                    department_id=plan.department_id if hasattr(plan, 'department_id') else None,
                    details=f'Deviation {plan.deviation} on {plan.date} (plan {plan.planned_count} vs actual {plan.actual_count})',
                )
                created.append(rec)
                # 发送通知（按规则中的 notification_settings 指定渠道）
                try:
                    channel = rule.notification_settings.get('channel') if rule.notification_settings else None
                except Exception:
                    channel = None
                if channel == 'email':
                    notifications.notify_via_email({'id': rule.id, 'name': getattr(rule, 'name', None), 'notification_settings': getattr(rule, 'notification_settings', {})}, {'record_id': rec.id, 'details': rec.details})
                else:
                    notifications.notify_via_logger({'id': rule.id, 'type': rule.alert_type}, {'record_id': rec.id, 'details': rec.details})
        else:
            # 回退行为：为未知类型生成一条说明性记录（可移除）
            rec = AlertRecord.objects.create(
                alert_type=rule.alert_type,
                severity='low',
                department_id=None,
                details=f'Rule {rule.id} ({rule.alert_type}) checked at {now.isoformat()}',
            )
            created.append(rec)
            # 通知未知类型的规则检查结果
            notifications.notify_via_logger({'id': rule.id, 'type': rule.alert_type}, {'record_id': rec.id, 'details': rec.details})

        # 支持证书到期检查：threshold 表示提前多少天触发预警
        if rule.alert_type == 'certificate_expiry':
            days = int(rule.threshold)
            cutoff = now.date() + timezone.timedelta(days=days)
            # 查询证书到期日在 cutoff 之前的员工
            try:
                Employee = __import__('apps.base.models', fromlist=['Employee']).Employee
                q = Employee.objects.filter(certificate_expiry__lte=cutoff, certificate_expiry__isnull=False)
                for emp in q:
                    rec = AlertRecord.objects.create(
                        alert_type=rule.alert_type,
                        severity='high' if (emp.certificate_expiry - now.date()).days <= 0 else 'medium',
                        department_id=emp.department_id if hasattr(emp, 'department_id') else None,
                        details=f'Employee {emp.name} certificate expires on {emp.certificate_expiry}',
                    )
                    created.append(rec)
                    # 通知证书到期告警
                    notifications.notify_via_logger({'id': rule.id, 'type': rule.alert_type}, {'record_id': rec.id, 'employee': emp.name, 'expiry': str(emp.certificate_expiry)})
            except Exception:
                # 如果 Employee 模型不存在或查询失败，则跳过此规则
                pass

    return created
