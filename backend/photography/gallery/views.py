from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth import authenticate, login
from django.middleware.csrf import get_token
from django.views.decorators.csrf import ensure_csrf_cookie
from django.utils.decorators import method_decorator
from .models import PhotoWork
from .serializers import PhotoWorkSerializer
from django.core.exceptions import ValidationError


class CSRFView(APIView):
    permission_classes = [AllowAny]

    @method_decorator(ensure_csrf_cookie)
    def get(self, request):
        return Response({'message': 'CSRF cookie set'})


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')

        # 写死的用户名和密码
        if username == 'admin' and password == 'admin123':
            # 手动创建用户会话
            from django.contrib.auth.models import User
            try:
                user = User.objects.get(username='admin')
            except User.DoesNotExist:
                # 如果用户不存在，创建用户
                user = User.objects.create_user(
                    username='admin',
                    password='admin123',
                    is_staff=True
                )

            # 手动登录用户
            from django.contrib.auth import login
            login(request, user)

            return Response({
                'message': '登录成功',
                'user': {'username': 'admin'}
            })
        else:
            return Response({
                'error': '用户名或密码错误'
            }, status=status.HTTP_401_UNAUTHORIZED)


class LogoutView(APIView):
    def post(self, request):
        from django.contrib.auth import logout
        logout(request)
        return Response({'message': '登出成功'})


class PhotoWorkListCreateView(generics.ListCreateAPIView):
    queryset = PhotoWork.objects.all()
    serializer_class = PhotoWorkSerializer

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsAuthenticated()]
        return [AllowAny()]

    def create(self, request, *args, **kwargs):
        try:
            return super().create(request, *args, **kwargs)
        except ValidationError as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )


class PhotoWorkDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = PhotoWork.objects.all()
    serializer_class = PhotoWorkSerializer

    def get_permissions(self):
        if self.request.method in ['PUT', 'PATCH', 'DELETE']:
            return [IsAuthenticated()]
        return [AllowAny()]