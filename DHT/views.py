from django.shortcuts import render, redirect
from django.contrib.auth import logout
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
import csv

from .models import Sensor, Measurement, Incident, AuditLog
from .utils import send_telegram_message, send_email_alert, send_whatsapp_alert


# =========================
# Pages HTML
# =========================
def home(request):
    mesures = Measurement.objects.order_by('-dt')[:6]
    return render(request, 'home.html', {'mesures': mesures})


def value(request):
    """
    Page qui affiche la dernière mesure (temp + hum)
    """
    last = Measurement.objects.order_by('-dt').first()
    return render(request, 'value.html', {'last': last})


def table(request):
    """
    Page HTML : tableau des mesures
    """
    return render(request, 'table.html')


def myChartTemp(request):
    return render(request, 'ChartTemp.html')


def myChartHum(request):
    return render(request, 'ChartHum.html')


def logout_view(request):
    logout(request)
    return redirect('home')


def incidents(request):
    incidents = Incident.objects.order_by('-depart')
    return render(request, 'incidents.html', {'incidents': incidents})


# =========================
# API JSON
# =========================
@api_view(['GET'])
def json_view(request):
    mesures = Measurement.objects.order_by('-dt')

    data = []
    for m in mesures:
        data.append({
            "temp": m.temp,
            "hum": m.hum,
            "dt": m.dt.strftime("%Y-%m-%d %H:%M:%S"),
        })

    return Response({"measurements": data})


# =========================
# API ESP8266 (POST)
# =========================
@csrf_exempt
@api_view(['POST'])
def api_save_dht11(request):
    try:
        temp_x = float(request.data.get('temp'))
        hum_x = float(request.data.get('hum'))
        sensor_id = request.data.get('sensor_id', 1)

        sensor = Sensor.objects.get(id=sensor_id)

        Measurement.objects.create(
            sensor=sensor,
            temp=temp_x,
            hum=hum_x
        )

        # 🚨 Détection d'incident (Cold Chain)
        if temp_x < sensor.min_temp or temp_x > sensor.max_temp:
            Incident.objects.create(
                sensor=sensor,
                temperature=temp_x,
                humidite=hum_x,
                description="Température hors plage (2–8°C)"
            )

            # 🚨 Envoi des alertes
            msg_alert = f"⚠️ ALERTE : {sensor.name} a dépassé le seuil ! Temp: {temp_x}°C"
            send_telegram_message(msg_alert)
            send_email_alert(f"Alerte Température - {sensor.name}", msg_alert)
            send_whatsapp_alert(msg_alert)

            # 📝 Audit
            AuditLog.objects.create(
                action="Alerte Déclenchée",
                details=f"Sensor: {sensor.name}, Temp: {temp_x}, Incident created."
            )

        return Response({"message": "Données enregistrées"}, status=201)

    except Exception as e:
        return Response({"error": str(e)}, status=400)


# =========================
# API TICKET MANAGEMENT
# =========================
@csrf_exempt
@api_view(['POST'])
def update_incident(request, incident_id):
    try:
        incident = Incident.objects.get(id=incident_id)
        
        # Récupérer les données
        new_status = request.data.get('statut')
        comment = request.data.get('commentaire')
        
        if new_status:
            incident.statut = new_status
            
        if comment:
            incident.commentaire = comment
            
        incident.save()
        
        # Log Audit
        AuditLog.objects.create(
            action="Mise à jour Ticket",
            details=f"Ticket #{incident.id} passed to {new_status}. Comment: {comment}"
        )
        
        return Response({"message": "Ticket mis à jour"}, status=200)

    except Incident.DoesNotExist:
        return Response({"error": "Ticket introuvable"}, status=404)


# =========================
# EXPORT CSV
# =========================
def export_mesures_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="mesures.csv"'

    writer = csv.writer(response)
    writer.writerow(['Capteur', 'Température (°C)', 'Humidité (%)', 'Date'])

    for m in Measurement.objects.all():
        writer.writerow([
            m.sensor.name,
            m.temp,
            m.hum,
            m.dt
        ])

    return response


def export_incidents_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="incidents.csv"'

    writer = csv.writer(response)
    writer.writerow([
        'Capteur',
        'Température',
        'Humidité',
        'Description',
        'Statut',
        'Début',
        'Fin'
    ])

    for i in Incident.objects.all():
        writer.writerow([
            i.sensor.name,
            i.temperature,
            i.humidite,
            i.description,
            i.get_statut_display(),
            i.depart,
            i.fin
        ])

    return response
