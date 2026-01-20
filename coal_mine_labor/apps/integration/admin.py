from django.contrib import admin
from .models import AttendanceSyncRecord, LocationData

admin.site.register(AttendanceSyncRecord)
admin.site.register(LocationData)
