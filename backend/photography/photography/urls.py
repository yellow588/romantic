from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.views.static import serve

urlpatterns = [
    path('api/admin/', admin.site.urls),
    path('api/', include('gallery.urls')),
]

# 始终提供媒体文件服务，无论 DEBUG 模式
def media_serve(request, path):
    return serve(request, path, document_root=settings.MEDIA_ROOT)

urlpatterns += [
    path('api/media/<path:path>', media_serve),
]