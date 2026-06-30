from django.urls import path
from .views import RegisterAPIView
urlpatterns = [
    path('create/',RegisterAPIView.as_view()),
]