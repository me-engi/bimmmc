from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('add/', views.add_diary, name='add'),

    path('edit/<int:pk>/', views.edit_diary, name='edit'),

    path('delete/<int:pk>/', views.delete_diary, name='delete'),

    # API endpoints
    path('api/diaries/', views.api_diary_list, name='api_diary_list'),
    path('api/diaries/<int:pk>/', views.api_diary_detail, name='api_diary_detail'),

]