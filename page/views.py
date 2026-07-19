from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from rest_framework.viewsets import ModelViewSet
from .models import Phone
from page.serializers import PhoneSerializer
from rest_framework.permissions import IsAuthenticated
from django.contrib.postgres.search import TrigramSimilarity


# Create your views here.
class PhoneModelViewset(ModelViewSet):
    queryset = Phone.objects.all()
    serializer_class = PhoneSerializer
    permission_classes = [IsAuthenticated, ]


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Phone.objects.all()
    serializer_class = PhoneSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['title']

    def get_queryset(self):
        """

        :return:
        :rtype:
        """
        search_query = self.request.query_params.get('search')
        queryset = Phone.objects.all()

        if search_query:
            queryset = queryset.annotate(
                similarity=TrigramSimilarity('title', search_query),
            ).filter(similarity__gt=0.1).order_by('-similarity')

        return queryset
