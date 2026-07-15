from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse

def home(request):
    return JsonResponse({
        "status": "Auth Service Running",
        "endpoints": ["/api/auth/register/", "/api/auth/login/"]
    })

urlpatterns = [
    path("", home),
    path("admin/", admin.site.urls),
    path("api/auth/", include("authentication.urls")),
]
