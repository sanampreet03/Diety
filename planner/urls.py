from django.urls import path
from . import views

urlpatterns = [

    path('', views.user_login, name='login'),

    path('result/', views.result, name='result'),

    path('diet-plan/', views.diet_plan, name='diet_plan'),

    path('progress/', views.progress, name='progress'),
    
    path('diet/', views.diet, name='diet'),

    path('signup/', views.signup, name='signup'),

    path('logout/', views.user_logout, name='logout'),


]