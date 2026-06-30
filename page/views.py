from rest_framework.viewsets import ModelViewSet
from .models import Phone
from page.serializers import PhoneSerializer
from rest_framework.permissions import IsAuthenticated



# Create your views here.
class PhoneModelViewset(ModelViewSet):
    queryset = Phone.objects.all()
    serializer_class = PhoneSerializer
    permission_classes = [IsAuthenticated,]