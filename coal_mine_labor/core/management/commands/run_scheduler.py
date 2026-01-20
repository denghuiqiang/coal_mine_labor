"""
Django 管理命令：运行后台调度器（APScheduler）

此命令会在当前进程中启动一个简单的后台调度器，用于定期触发预警检查任务。
示例用法：
    python manage.py run_scheduler

注意：该实现适用于开发/演示环境；生产环境应使用专门的任务队列或进程守护（如 systemd、supervisor、Celery Beat）。
"""
import logging
import time
from django.core.management.base import BaseCommand
from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger
from django.utils import timezone

from apps.warning.tasks import check_alert_rules

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = 'Run background scheduler for periodic tasks (e.g., alert checks)'

    def handle(self, *args, **options):
        # 创建后台调度器
        scheduler = BackgroundScheduler()

        # 添加定时任务：每 60 秒执行一次预警规则检查（开发示例）
        scheduler.add_job(
            check_alert_rules,
            trigger=IntervalTrigger(seconds=60),
            next_run_time=timezone.now(),
            id='check_alert_rules',
            replace_existing=True,
        )

        # 启动调度器
        scheduler.start()
        self.stdout.write(self.style.SUCCESS('Scheduler started. Press Ctrl+C to exit.'))
        try:
            # 主线程睡眠以保持进程存活，调度器在后台线程运行任务
            while True:
                time.sleep(1)
        except (KeyboardInterrupt, SystemExit):
            # 捕捉退出信号并关闭调度器
            scheduler.shutdown()
            self.stdout.write(self.style.SUCCESS('Scheduler stopped.'))
            self.stdout.write(self.style.SUCCESS('Scheduler stopped.'))
