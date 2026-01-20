from django.test import TestCase
from unittest.mock import patch
from apps.warning.models import AlertRule
from apps.dynamic_control.models import DailyLaborPlan
from apps.base.models import Organization
from apps.warning import tasks
from datetime import date
from django.core import mail
import apps.warning.notifications as notifications



class NotificationTests(TestCase):
    def setUp(self):
        self.dept = Organization.objects.create(name='NotifyDept')

    @patch('apps.warning.notifications.notify_via_logger')
    def test_logger_notification_called_on_staffing_deviation(self, mock_logger_notify):
        # 创建规则使偏差触发
        rule = AlertRule.objects.create(alert_type='staffing_deviation', threshold=2, check_frequency=60, is_active=True, notification_settings={})
        DailyLaborPlan.objects.create(
            date=date.today(),
            shift='day',
            department=self.dept,
            planned_count=10,
            actual_count=5,
            deviation=-5,
        )

        tasks.check_alert_rules()

        self.assertTrue(mock_logger_notify.called)

    @patch('django.core.mail.send_mail')
    def test_email_notification_called_on_staffing_deviation(self, mock_send_mail):
        # 创建规则并配置收件人
        rule = AlertRule.objects.create(alert_type='staffing_deviation', threshold=2, check_frequency=60, is_active=True, notification_settings={'channel':'email','recipients':['ops@example.com']})
        DailyLaborPlan.objects.create(
            date=date.today(),
            shift='day',
            department=self.dept,
            planned_count=10,
            actual_count=5,
            deviation=-5,
        )

        tasks.check_alert_rules()

        self.assertTrue(mock_send_mail.called)

    @patch('apps.warning.notifications.requests.post')
    def test_dingtalk_notification_invoked(self, mock_post):
        rule = AlertRule.objects.create(alert_type='staffing_deviation', threshold=2, check_frequency=60, is_active=True, notification_settings={'channel':'dingtalk','webhook_url':'https://example.com/webhook'})
        DailyLaborPlan.objects.create(
            date=date.today(),
            shift='day',
            department=self.dept,
            planned_count=10,
            actual_count=5,
            deviation=-5,
        )
        notifications.notify_via_dingtalk({'id': rule.id, 'notification_settings': rule.notification_settings}, {'record_id': 1, 'details': 'test'})
        self.assertTrue(mock_post.called)

    @patch('apps.warning.notifications.requests.post')
    def test_wechat_notification_invoked(self, mock_post):
        rule = AlertRule.objects.create(alert_type='staffing_deviation', threshold=2, check_frequency=60, is_active=True, notification_settings={'channel':'wechat','webhook_url':'https://example.com/webhook'})
        DailyLaborPlan.objects.create(
            date=date.today(),
            shift='day',
            department=self.dept,
            planned_count=10,
            actual_count=5,
            deviation=-5,
        )
        notifications.notify_via_wechat({'id': rule.id, 'notification_settings': rule.notification_settings}, {'record_id': 1, 'details': 'test'})
        self.assertTrue(mock_post.called)
