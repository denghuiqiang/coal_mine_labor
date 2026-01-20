from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import AttendanceSyncRecord, LocationData
from .serializers import AttendanceSyncRecordSerializer, LocationDataSerializer


class AttendanceSyncRecordViewSet(viewsets.ModelViewSet):
    """考勤同步记录视图集：用于查看历史同步任务结果。"""
    queryset = AttendanceSyncRecord.objects.all()
    serializer_class = AttendanceSyncRecordSerializer


class LocationDataViewSet(viewsets.ModelViewSet):
    """位置数据视图集：用于存储与查询人员定位信息的记录。"""
    queryset = LocationData.objects.all()
    serializer_class = LocationDataSerializer


@api_view(['POST'])
def attendance_sync(request):
    """示例接口：触发一次考勤同步任务并保存记录。

    实际实现应与外部考勤系统对接并处理增量数据、冲突解决与重试策略。
    """
    rec = AttendanceSyncRecord.objects.create(status='ok', details='synced')
    return Response(AttendanceSyncRecordSerializer(rec).data)


@api_view(['GET'])
def location_data(request):
    """示例接口：返回部分人员定位数据（仅用于演示）。"""
    data = LocationData.objects.all()[:100]
    return Response(LocationDataSerializer(data, many=True).data)
