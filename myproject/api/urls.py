from django.urls import path
from . import views

urlpatterns = [
    path('', views.getTasks),
    path('task/<str:pk>/', views.getTask),
    path('create/', views.createTask),
    path('update/<str:pk>/', views.updateTask),
    path('delete/<str:pk>/', views.deleteTask),
]