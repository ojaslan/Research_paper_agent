from django.urls import path, include
from django.http import JsonResponse

def home(request):
    return JsonResponse({"status": "Literature AI running"})

urlpatterns = [
    path("", home),
    path("api/literature/", include("agent_app.urls")),
]
