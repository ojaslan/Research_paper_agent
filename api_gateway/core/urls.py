from django.urls import path, include
from django.http import JsonResponse

def home(request):
    return JsonResponse({"status": "API Gateway running"})

urlpatterns = [
    path("", home),
    path("api/research/", include("gateway.urls")),
]
