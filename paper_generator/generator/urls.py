from django.urls import path
from .views import GeneratePaperView

urlpatterns = [
    path("generate/", GeneratePaperView.as_view()),
]
