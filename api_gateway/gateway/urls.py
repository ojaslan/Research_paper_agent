from django.urls import path
from .views import FullResearchFlow

urlpatterns = [
    path("full/", FullResearchFlow.as_view()),
]
