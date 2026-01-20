
from django.db import models


class Organization(models.Model):
    """
    组织架构模型。

    字段说明：
    - name: 组织名称
    - parent: 父级组织（自引用）
    - type: 组织类型（例如：矿区、分厂、部门）
    - level: 组织层级（整数，便于查询）
    - path: 层级路径（例如 "1/12/123"）
    """
    name = models.CharField(max_length=200)
    parent = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL)
    type = models.CharField(max_length=50, blank=True)
    level = models.IntegerField(default=0)
    path = models.CharField(max_length=500, blank=True)

    def __str__(self):
        return self.name


class Position(models.Model):
    """
    岗位模型：表示公司内的某个岗位或职务。

    - department: 所属组织（Organization）
    - requirements: 岗位要求（文本）
    - is_critical: 是否为关键岗位
    - standard_staffing: 标准定员（整数）
    """
    name = models.CharField(max_length=200)
    department = models.ForeignKey(Organization, on_delete=models.CASCADE)
    requirements = models.TextField(blank=True)
    is_critical = models.BooleanField(default=False)
    standard_staffing = models.IntegerField(default=0)

    def __str__(self):
        return self.name


class StaffingStandard(models.Model):
    """定员标准：根据区域或岗位指定标准人数及生效日期。"""
    position = models.ForeignKey(Position, on_delete=models.CASCADE)
    area_id = models.CharField(max_length=100, blank=True)
    standard_count = models.IntegerField(default=0)
    effective_date = models.DateField()


class Equipment(models.Model):
    """设备模型：记录设备基本信息及维护记录（简化）。"""
    name = models.CharField(max_length=200)
    type = models.CharField(max_length=100, blank=True)
    location = models.CharField(max_length=200, blank=True)
    status = models.CharField(max_length=50, blank=True)
    maintenance_record = models.TextField(blank=True)


class Employee(models.Model):
    """员工模型（简化）：用于示例性地记录证书到期等信息。"""
    name = models.CharField(max_length=200)
    department = models.ForeignKey(Organization, on_delete=models.CASCADE)
    certificate_expiry = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.name
