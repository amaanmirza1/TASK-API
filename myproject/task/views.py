from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse

def get_tasks(request):
    return JsonResponse({"message": "Task API working 🚀"})