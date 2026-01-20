from django.contrib import admin
from .models import StaffingPlan, DailyLaborPlan, LaborTransfer

admin.site.register(StaffingPlan)
admin.site.register(DailyLaborPlan)
admin.site.register(LaborTransfer)
