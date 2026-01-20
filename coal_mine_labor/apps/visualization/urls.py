from django.urls import path, include
from rest_framework import routers
from .views import DashboardStatViewSet, mine_map, labor_distribution

router = routers.DefaultRouter()
router.register(r'dashboard/stats', DashboardStatViewSet, basename='dashboard-stats')

urlpatterns = [
    path('', include(router.urls)),
    path('visualization/mine-map/', mine_map, name='mine-map'),
    path('visualization/labor-distribution/', labor_distribution, name='labor-distribution'),
]
