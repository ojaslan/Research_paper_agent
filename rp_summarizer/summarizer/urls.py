from django.urls import path
from .views import upload_pdf

urlpatterns = [
    path("api/summarizer/upload/", upload_pdf),
]
