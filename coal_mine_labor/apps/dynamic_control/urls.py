from django.urls import path, include
from rest_framework import routers
from .views import StaffingPlanViewSet, DailyLaborPlanViewSet, LaborTransferViewSet

router = routers.DefaultRouter()
router.register(r'dynamic/staffing-plans', StaffingPlanViewSet)
router.register(r'dynamic/daily-plans', DailyLaborPlanViewSet)
router.register(r'dynamic/transfers', LaborTransferViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
