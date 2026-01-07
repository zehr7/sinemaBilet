from django.urls import path
from . import views

urlpatterns = [
    # Ana sayfa: Film listesi
    path('', views.movie_list, name='movie_list'),
    
    # Detay sayfası: Bilet alma ve Koltuk seçimi
    path('movie/<int:pk>/', views.movie_detail, name='movie_detail'),
]