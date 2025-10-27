from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),       
    path('info/', views.info_view, name='info'),
    path('hobbies/', views.hobbies_view, name='hobbies'),
]

