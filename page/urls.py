from django.urls import path, include
from rest_framework import routers
from .views import PhoneModelViewset, ProductViewSet

router = routers.SimpleRouter()

router.register(r'phone', PhoneModelViewset, basename='phone')
router.register(r'search', ProductViewSet, basename='search')

urlpatterns = [
    path('', include(router.urls)),
]
