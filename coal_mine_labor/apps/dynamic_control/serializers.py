from rest_framework import serializers
from .models import StaffingPlan, DailyLaborPlan, LaborTransfer


class StaffingPlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = StaffingPlan
        fields = '__all__'


class DailyLaborPlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = DailyLaborPlan
        fields = '__all__'


class LaborTransferSerializer(serializers.ModelSerializer):
    class Meta:
        model = LaborTransfer
        fields = '__all__'
