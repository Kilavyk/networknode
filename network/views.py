from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

from .models import NetworkNode
from .permissions import IsActiveUser
from .serializers import NetworkNodeSerializer


class NetworkNodeViewSet(viewsets.ModelViewSet):
    """
    API endpoint для управления узлами сети.
    Предоставляет операции CRUD для узлов иерархической сети поставщиков.
    """
    queryset = NetworkNode.objects.all()
    serializer_class = NetworkNodeSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated, IsActiveUser]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ["country"]
