from django.urls import path,include
from rest_framework import routers
from .views import PhoneModelViewset
router = routers.SimpleRouter()
router.register(r'phone',PhoneModelViewset)
urlpatterns = [

    path('', include(router.urls)),

]
# urlpatterns += router.urls

