"""
URL configuration for AI Stock Insight WebEasy project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/users/', include('apps.users.urls')),
    path('api/v1/stocks/', include('apps.stocks.urls')),
    path('api/v1/', include('apps.api.urls')),
]

# 開發環境下提供靜態檔案和媒體檔案
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)





















