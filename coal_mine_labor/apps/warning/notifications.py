"""Notification backends for alert delivery.

This module provides simple pluggable notification functions used by the
alerting tasks. In production you'd replace or extend these with real
email/WeChat/DingTalk integrations.
"""
import logging
from typing import Dict, Any
from django.conf import settings
import django.core.mail as mail
import requests

logger = logging.getLogger(__name__)


def notify_via_logger(rule: Dict[str, Any], record: Dict[str, Any]) -> None:
    """Log an alert (used in tests and as a default fallback)."""
    logger.info("ALERT TRIGGERED: rule=%s record=%s", rule, record)


def notify_via_email(rule: Dict[str, Any], record: Dict[str, Any]) -> None:
    """Send an email for the alert.

    Expects `rule` to contain optional `name` and `notification_settings.recipients`.
    """
    subject = f"告警：{rule.get('name', rule.get('type', '未命名规则'))}"
    body = f"触发告警：{record}"
    recipients = []
    try:
        ns = rule.get('notification_settings') if isinstance(rule, dict) else {}
        recipients = ns.get('recipients', []) if ns else []
    except Exception:
        recipients = []

    if not recipients:
        # No recipients configured — fallback to logging
        logger.warning('No recipients configured for email alert; skipping send: %s', record)
        return

    from_email = getattr(settings, 'DEFAULT_FROM_EMAIL', 'no-reply@example.com')
    mail.send_mail(subject, body, from_email, recipients)


def notify_via_dingtalk(rule: Dict[str, Any], record: Dict[str, Any]) -> None:
    """Send a DingTalk message via incoming webhook.

    Expects `rule` or `rule['notification_settings']` to contain
    `webhook_url` (the DingTalk incoming webhook URL). If `secret` is
    provided, the caller must implement signing (not included here).
    """
    ns = getattr(rule, 'notification_settings', {}) if not isinstance(rule, dict) else rule.get('notification_settings', {})
    webhook = ns.get('webhook_url')
    if not webhook:
        logger.warning('DingTalk webhook not configured for rule %s', rule)
        return

    text = ns.get('message_template', f'Alert: {record}')
    payload = {
        'msgtype': 'text',
        'text': {'content': text},
    }
    try:
        resp = requests.post(webhook, json=payload, timeout=5)
        resp.raise_for_status()
        logger.info('DingTalk notify sent, status=%s', resp.status_code)
    except Exception as e:
        logger.exception('Failed to send DingTalk notification: %s', e)


def notify_via_wechat(rule: Dict[str, Any], record: Dict[str, Any]) -> None:
    """Send a WeChat (企业微信) message via webhook or API.

    Expects `notification_settings` to contain `webhook_url` or `api` config.
    This implementation supports webhook_url for simple incoming-webhook usage.
    """
    ns = getattr(rule, 'notification_settings', {}) if not isinstance(rule, dict) else rule.get('notification_settings', {})
    webhook = ns.get('webhook_url')
    if not webhook:
        logger.warning('WeChat webhook not configured for rule %s', rule)
        return

    payload = {
        'msgtype': 'text',
        'text': {'content': ns.get('message_template', f'Alert: {record}')},
    }
    try:
        resp = requests.post(webhook, json=payload, timeout=5)
        resp.raise_for_status()
        logger.info('WeChat notify sent, status=%s', resp.status_code)
    except Exception as e:
        logger.exception('Failed to send WeChat notification: %s', e)
