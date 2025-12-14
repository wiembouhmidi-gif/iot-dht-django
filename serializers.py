from rest_framework import serializers
from .models import DHTData

class DHTDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = DHTData
        fields = '__all__'
