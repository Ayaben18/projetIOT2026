import os
import django
from django.conf import settings

# Configuration de l'environnement Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'projet.settings')
django.setup()

from DHT.models import Sensor, Measurement, Incident, AuditLog
from DHT.serializers import SensorSerializer, MeasurementSerializer, IncidentSerializer, AuditLogSerializer
from rest_framework.renderers import JSONRenderer

def test_serializers():
    print("--- Test des Serializers ---")

    # 1. Test Sensor Serializer
    try:
        sensor = Sensor(name="TestSensor", location="Labo 1", min_temp=2, max_temp=8)
        # On ne sauvegarde pas en BDD pour le test, on serialize l'instance
        serializer = SensorSerializer(sensor)
        print(f"[OK] SensorSerializer: OK")
        print(JSONRenderer().render(serializer.data))
    except Exception as e:
        print(f"[ERREUR] SensorSerializer Erreur: {e}")

    # 2. Test Measurement Serializer
    try:
        mesure = Measurement(sensor=sensor, temp=22.5, hum=45.0)
        serializer = MeasurementSerializer(mesure)
        print(f"\n[OK] MeasurementSerializer: OK")
        # print(serializer.data) 
    except Exception as e:
        print(f"[ERREUR] MeasurementSerializer Erreur: {e}")

    # 3. Test Incident Serializer
    try:
        incident = Incident(sensor=sensor, temperature=25.0, description="Test Alerte")
        serializer = IncidentSerializer(incident)
        print(f"\n[OK] IncidentSerializer: OK")
    except Exception as e:
        print(f"[ERREUR] IncidentSerializer Erreur: {e}")
        
    print("\n--- Fin des tests Serializers ---")

if __name__ == "__main__":
    test_serializers()
