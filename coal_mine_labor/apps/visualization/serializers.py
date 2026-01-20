from rest_framework import serializers
from .models import DashboardStat, MineMapArea


class DashboardStatSerializer(serializers.ModelSerializer):
    class Meta:
        model = DashboardStat
        fields = '__all__'


class MineMapAreaSerializer(serializers.ModelSerializer):
    class Meta:
        model = MineMapArea
        fields = '__all__'
