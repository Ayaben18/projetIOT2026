from django.urls import path
from . import views

urlpatterns = [
    path('value/', views.value, name='value'),
    path('table/', views.table, name='table'),
    path('chart-temp/', views.myChartTemp, name='myChartTemp'),
    path('chart-hum/', views.myChartHum, name='myChartHum'),
    path('json/', views.json_view, name='json'),
    path('logout/', views.logout_view, name='logout'),

    # 🔔 Incidents
    path('incidents/', views.incidents, name='incidents'),

    # 📤 Export CSV
    path('export/mesures/', views.export_mesures_csv, name='export_mesures_csv'),
    path('export/incidents/', views.export_incidents_csv, name='export_incidents_csv'),

    # 📡 API ESP8266
    path('api/post/', views.api_save_dht11, name='api_save'),
    
    # 🎫 API Management Ticket
    path('api/incident/<int:incident_id>/update/', views.update_incident, name='update_incident'),
]
