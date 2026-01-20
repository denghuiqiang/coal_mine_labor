from django.test import TestCase
from rest_framework.test import APIClient
from django.contrib.auth.models import User, Group
from apps.base.models import Organization, Position


class RBACPermissionTests(TestCase):
    """测试 RolePermission 在 API 视图上的效果"""

    def setUp(self):
        # 创建示例数据
        self.org = Organization.objects.create(name='Dept1')
        self.pos = Position.objects.create(name='Pos1', department=self.org)

        # 创建用户
        self.user = User.objects.create_user(username='bob', password='pwd')
        self.admin_user = User.objects.create_user(username='alice', password='pwd')

        # 创建组
        self.admin_group, _ = Group.objects.get_or_create(name='Admin')
        self.hr_group, _ = Group.objects.get_or_create(name='HR')

        # 将 alice 加入 Admin 组
        self.admin_user.groups.add(self.admin_group)

        self.client = APIClient()

    def test_unauthorized_user_cannot_access_admin_only_orgs(self):
        # 对未归属 Admin 的用户请求组织列表，应被拒绝（403）
        self.client.force_authenticate(user=self.user)
        resp = self.client.get('/api/organizations/')
        self.assertEqual(resp.status_code, 403)

    def test_admin_user_can_access_organizations(self):
        # Admin 用户应能访问组织接口
        self.client.force_authenticate(user=self.admin_user)
        resp = self.client.get('/api/organizations/')
        self.assertEqual(resp.status_code, 200)

    def test_hr_or_admin_can_access_positions(self):
        # 未授权用户不能访问岗位
        self.client.force_authenticate(user=self.user)
        resp = self.client.get('/api/positions/')
        self.assertEqual(resp.status_code, 403)

        # HR 用户可以访问
        self.user.groups.add(self.hr_group)
        resp2 = self.client.get('/api/positions/')
        self.assertEqual(resp2.status_code, 200)
