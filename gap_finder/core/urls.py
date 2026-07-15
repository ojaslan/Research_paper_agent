from django.urls import path, include
from django.http import JsonResponse

def home(request):
    return JsonResponse({"status": "Gap Finder running"})

urlpatterns = [
    path("", home),
    path("api/gap/", include("gap.urls")),
]
