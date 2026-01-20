from django.urls import path, include
from rest_framework import routers
from .views import AttendanceSyncRecordViewSet, LocationDataViewSet, attendance_sync, location_data

router = routers.DefaultRouter()
router.register(r'integration/attendance-records', AttendanceSyncRecordViewSet)
router.register(r'integration/location-records', LocationDataViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('integration/attendance-sync/', attendance_sync, name='attendance-sync'),
    path('integration/location-data/', location_data, name='location-data'),
]
