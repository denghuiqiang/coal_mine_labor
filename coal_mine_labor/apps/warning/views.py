from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import AlertRecord
from .serializers import AlertRecordSerializer


class AlertRecordViewSet(viewsets.ModelViewSet):
    queryset = AlertRecord.objects.all().order_by('-trigger_time')
    serializer_class = AlertRecordSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import AlertRule, AlertRecord
from .serializers import AlertRuleSerializer, AlertRecordSerializer


class AlertRuleViewSet(viewsets.ModelViewSet):
    """预警规则视图集：用于规则的 CRUD 管理。"""
    queryset = AlertRule.objects.all()
    serializer_class = AlertRuleSerializer


class AlertRecordViewSet(viewsets.ModelViewSet):
    """预警记录视图集：展示与处理预警记录。

    包含一个自定义 action `resolve`，用于将预警标记为已处理并记录处理说明。
    """
    queryset = AlertRecord.objects.all()
    serializer_class = AlertRecordSerializer

    @action(detail=True, methods=['put'])
    def resolve(self, request, pk=None):
        """处理指定预警：设置状态为 `resolved` 并保存可选的处理说明。"""
        alert = self.get_object()
        alert.status = 'resolved'
        alert.resolution = request.data.get('resolution', '')
        alert.save()
        return Response(self.serializer_class(alert).data)
