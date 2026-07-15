from django.urls import path
from .views import LiteratureReviewView

urlpatterns = [
    path("review/", LiteratureReviewView.as_view()),
]
