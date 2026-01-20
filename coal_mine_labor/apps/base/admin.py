from django.contrib import admin
from .models import Organization, Position, StaffingStandard, Equipment

from .models import Employee

admin.site.register(Organization)
admin.site.register(Position)
admin.site.register(StaffingStandard)
admin.site.register(Equipment)
admin.site.register(Employee)
