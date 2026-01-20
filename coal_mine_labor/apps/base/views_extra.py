"""
一些额外的轻量级视图函数。

这里提供了一个返回组织树（扁平结构）的示例接口，前端可以据此构建树形控件。
"""
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Organization


@api_view(['GET'])
def organizations_tree(request):
    """返回组织列表的简单扁平表示（示例）。

    注意：对于大型组织建议使用递归查询或专门的树形数据结构（如 django-mptt）。
    """
    qs = Organization.objects.all()
    data = []
    for org in qs:
        data.append({'id': org.id, 'name': org.name, 'parent': org.parent_id})
    return Response(data)
