from django.db import models


class AttendanceSyncRecord(models.Model):
    run_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50)
    details = models.TextField(blank=True)


class LocationData(models.Model):
    employee_id = models.CharField(max_length=100)
    timestamp = models.DateTimeField()
    location = models.JSONField(default=dict)
