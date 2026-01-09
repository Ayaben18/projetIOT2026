from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import MeasurementSerializer
from DHT.models import Sensor          # ✅

@api_view(['POST'])
def post_measurement(request):
    serializer = MeasurementSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    # 🔥 TRÈS IMPORTANT POUR DEBUG
    print("ERREURS SERIALIZER :", serializer.errors)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
