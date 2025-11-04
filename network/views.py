from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.authentication import TokenAuthentication
from .models import NetworkNode
from .serializers import NetworkNodeSerializer
from .permissions import IsActiveUser


class NetworkNodeViewSet(viewsets.ModelViewSet):
    """ViewSet для CRUD операций с NetworkNode."""
    queryset = NetworkNode.objects.all()
    serializer_class = NetworkNodeSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated, IsActiveUser]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['country']
