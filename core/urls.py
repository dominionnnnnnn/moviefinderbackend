from django.urls import path
from .views import AnalyzeView, StatusView

urlpatterns = [
    path("analyze/", AnalyzeView.as_view(), name="analyze"),
    path("status/", StatusView.as_view(), name="status"),
]
