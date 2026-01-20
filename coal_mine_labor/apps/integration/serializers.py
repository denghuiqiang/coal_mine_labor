from rest_framework import serializers
from .models import AttendanceSyncRecord, LocationData


class AttendanceSyncRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = AttendanceSyncRecord
        fields = '__all__'


class LocationDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = LocationData
        fields = '__all__'
