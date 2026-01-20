from django.test import TestCase
from apps.warning.models import AlertRule, AlertRecord
from apps.dynamic_control.models import DailyLaborPlan
from apps.warning.tasks import check_alert_rules
from apps.base.models import Organization
from datetime import date
from datetime import timedelta
from apps.base.models import Employee


class WarningTasksTests(TestCase):
    """测试预警任务逻辑"""

    def setUp(self):
        # 创建一个部门
        self.dept = Organization.objects.create(name='TestDept')

    def test_staffing_deviation_triggers_alert(self):
        # 创建一个规则：偏差阈值为 5
        rule = AlertRule.objects.create(alert_type='staffing_deviation', threshold=5, check_frequency=60, is_active=True)

        # 创建一个 DailyLaborPlan，其偏差为 8 (> threshold)
        plan = DailyLaborPlan.objects.create(
            date=date.today(),
            shift='day',
            department=self.dept,
            planned_count=10,
            actual_count=2,
            deviation=-8,
        )

        created = check_alert_rules()
        # 应至少创建一条预警记录
        self.assertTrue(len(created) >= 1)
        # 数据库中应存在对应的 AlertRecord
        self.assertTrue(AlertRecord.objects.filter(alert_type='staffing_deviation').exists())

    def test_certificate_expiry_triggers_alert(self):
        # 创建证书到期规则：提前 7 天触发
        rule = AlertRule.objects.create(alert_type='certificate_expiry', threshold=7, check_frequency=60, is_active=True)
        # 创建一个员工，证书明天到期
        emp = Employee.objects.create(name='Tom', department=self.dept, certificate_expiry=date.today() + timedelta(days=1))
        created = check_alert_rules()
        self.assertTrue(any(r.alert_type == 'certificate_expiry' for r in created))
        self.assertTrue(AlertRecord.objects.filter(alert_type='certificate_expiry').exists())
