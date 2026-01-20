from django.db import models


class DashboardStat(models.Model):
    key = models.CharField(max_length=200)
    value = models.FloatField(default=0)


class MineMapArea(models.Model):
    name = models.CharField(max_length=200)
    geo = models.JSONField(default=dict, blank=True)
