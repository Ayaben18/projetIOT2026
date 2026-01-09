# serializers.py
from rest_framework import serializers
from DHT.models import Measurement   # ✅ CORRECT


class MeasurementSerializer(serializers.ModelSerializer):
    class Meta:
        model = Measurement
        fields = ['temp', 'hum', 'dt']
        # Ajoute cette ligne pour que 'dt' ne soit plus obligatoire à l'envoi
        read_only_fields = ['dt']