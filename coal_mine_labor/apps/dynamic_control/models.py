from django.db import models


class StaffingPlan(models.Model):
    """定员计划模型：用于记录计划中的人员定员安排。"""
    PLAN_TYPES = (("annual", "Annual"), ("monthly", "Monthly"), ("ad-hoc", "Ad-hoc"))
    plan_type = models.CharField(max_length=50, choices=PLAN_TYPES)
    department = models.ForeignKey('base.Organization', on_delete=models.CASCADE)
    period_start = models.DateField()
    period_end = models.DateField()
    planned_count = models.IntegerField(default=0)
    status = models.CharField(max_length=50, default='draft')


class DailyLaborPlan(models.Model):
    """每日用工计划：记录每天班次的计划与实际人数及偏差。"""
    date = models.DateField()
    shift = models.CharField(max_length=50, blank=True)
    department = models.ForeignKey('base.Organization', on_delete=models.CASCADE)
    planned_count = models.IntegerField(default=0)
    actual_count = models.IntegerField(default=0)
    deviation = models.IntegerField(default=0)


class LaborTransfer(models.Model):
    """人员调剂记录：从一个部门调剂到另一个部门的临时记录。"""
    from_dept = models.ForeignKey('base.Organization', related_name='transfer_from', on_delete=models.CASCADE)
    to_dept = models.ForeignKey('base.Organization', related_name='transfer_to', on_delete=models.CASCADE)
    employee_count = models.IntegerField(default=0)
    transfer_date = models.DateField()
    reason = models.TextField(blank=True)
    status = models.CharField(max_length=50, default='pending')
