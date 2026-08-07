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

    # Internship Management
    path('interns/', views.intern_list, name='intern_list'),
    path('interns/add/', views.intern_add, name='intern_add'),
    path('tasks/', views.task_list, name='task_list'),
    path('tasks/add/', views.task_add, name='task_add'),

    # Authentication
    path('signup/', views.signup_view, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile_view, name='profile'),

    # API Authentication
    path('api/register/', views.api_register, name='api_register'),
    path('api/login/', views.api_login, name='api_login'),

    # API endpoints for Internship Management
    path('api/interns/', views.api_intern_list, name='api_intern_list'),
    path('api/interns/<int:pk>/', views.api_intern_detail, name='api_intern_detail'),
    path('api/tasks/', views.api_task_list, name='api_task_list'),
    path('api/tasks/<int:pk>/', views.api_task_detail, name='api_task_detail'),
]