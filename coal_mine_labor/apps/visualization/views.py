from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import DashboardStat, MineMapArea
from .serializers import DashboardStatSerializer, MineMapAreaSerializer


class DashboardStatViewSet(viewsets.ReadOnlyModelViewSet):
    """首页看板统计视图集（只读）：提供系统关键指标的读取接口。"""
    queryset = DashboardStat.objects.all()
    serializer_class = DashboardStatSerializer


@api_view(['GET'])
def mine_map(request):
    """返回矿井地图（区域）数据，用于前端绘制矿区平面图或地图图层。"""
    areas = MineMapArea.objects.all()
    return Response(MineMapAreaSerializer(areas, many=True).data)


@api_view(['GET'])
def labor_distribution(request):
    """返回用工分布数据示例（开发占位）。

    实际实现应统计各区域/岗位的在岗人数、出勤率等，并返回便于前端绘图的结构。
    """
    data = {"total_workers": 120, "by_area": []}
    return Response(data)
