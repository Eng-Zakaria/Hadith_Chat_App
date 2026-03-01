from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),
    path('login/', views.loginUser, name='login'), 
    path('answer/', views.answer, name='answer'),
    path('logout/', views.logout, name='logout'),
    path('search/', views.search_history, name='search_history'),
        ]
