from django.urls import path
from apps.prediction.views import PredictionView

urlpatterns = [
    path("predict/", PredictionView.as_view(), name="prediction-predict"),
]
