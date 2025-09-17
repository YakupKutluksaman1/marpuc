from django.urls import path
from . import views

app_name = 'cafe'

urlpatterns = [
    path('', views.home, name='home'),
    path('menu/', views.menu, name='menu'),
    path('category/<int:category_id>/', views.category_detail, name='category_detail'),
    path('location/', views.location, name='location'),
]
