from django.contrib import admin
from .models import AlertRule, AlertRecord

admin.site.register(AlertRule)
admin.site.register(AlertRecord)
