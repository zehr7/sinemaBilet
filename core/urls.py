from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
# BU SATIR EKSİK OLDUĞU İÇİN HATA ALIYORSUN:
from movies import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')), 
    path('register/', views.register, name='register'),
    path('', include('movies.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)