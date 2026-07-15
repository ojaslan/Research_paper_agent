from django.urls import path
from .views import GapView

urlpatterns = [
    path("analyze/", GapView.as_view()),
]
