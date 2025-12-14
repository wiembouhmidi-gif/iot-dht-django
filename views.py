from rest_framework import viewsets
from .models import DHTData
from .serializers import DHTDataSerializer

class DHTDataViewSet(viewsets.ModelViewSet):
    queryset = DHTData.objects.all()
    serializer_class = DHTDataSerializer
