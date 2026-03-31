from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse  # 👈 important

def home(request):
    return HttpResponse("Welcome to Task Manager API ")

urlpatterns = [
    path('', home),  # 👈 root URL
    path('admin/', admin.site.urls),
    path('api/', include('task.urls')),
]