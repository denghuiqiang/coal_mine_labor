from django.urls import path, include
from rest_framework import routers
from .views import AlertRuleViewSet, AlertRecordViewSet

router = routers.DefaultRouter()
router.register(r'alerts/rules', AlertRuleViewSet)
router.register(r'alerts/records', AlertRecordViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
