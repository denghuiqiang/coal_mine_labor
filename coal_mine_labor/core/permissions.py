"""
RBAC 权限示例：

提供一个简单的 DRF 权限类 `RolePermission`，
允许在视图上设置 `required_groups = ['GroupA','GroupB']` 来限定访问。

注意：此实现为示例，生产环境应结合更完善的角色模型和权限检查。
"""
from rest_framework.permissions import BasePermission


class RolePermission(BasePermission):
    """检查请求用户是否属于视图声明的任一所需组。

    使用方法：在视图中设置 `required_groups = ['HR', 'Admin']`。
    如果未设置 `required_groups`，默认允许访问（兼容向后行为）。
    超级用户（`is_superuser`）自动获得访问权限。
    """

    def has_permission(self, request, view):
        required = getattr(view, 'required_groups', None)
        # 未声明所需组 —— 不做限制（可按需改为默认拒绝）
        if not required:
            return True

        user = request.user
        if not user or not user.is_authenticated:
            return False

        if user.is_superuser:
            return True

        user_groups = {g.name for g in user.groups.all()}
        return bool(set(required) & user_groups)
