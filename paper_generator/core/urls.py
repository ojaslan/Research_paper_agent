from django.urls import path, include
from django.http import JsonResponse

def home(request):
    return JsonResponse({"status": "Paper Generator running"})

urlpatterns = [
    path("", home),
    path("api/paper/", include("generator.urls")),
]
