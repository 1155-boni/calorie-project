from django.urls import path 
from . import views 

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.addfood, name = 'addfood'),
    path('reset/', views.reset, name = 'reset'),
    path('delete/<int:pk>/', views.delete, name = 'delete')
]