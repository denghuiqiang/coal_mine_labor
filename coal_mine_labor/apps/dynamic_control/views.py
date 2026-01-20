from rest_framework import viewsets
from .models import StaffingPlan, DailyLaborPlan, LaborTransfer
from .serializers import StaffingPlanSerializer, DailyLaborPlanSerializer, LaborTransferSerializer


class StaffingPlanViewSet(viewsets.ModelViewSet):
    queryset = StaffingPlan.objects.all()
    serializer_class = StaffingPlanSerializer


class DailyLaborPlanViewSet(viewsets.ModelViewSet):
    queryset = DailyLaborPlan.objects.all()
    serializer_class = DailyLaborPlanSerializer


class LaborTransferViewSet(viewsets.ModelViewSet):
    queryset = LaborTransfer.objects.all()
    serializer_class = LaborTransferSerializer
