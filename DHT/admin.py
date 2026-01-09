from django.contrib import admin
from .models import Sensor, Measurement, Operateur, Incident

admin.site.register(Sensor)
admin.site.register(Measurement)
admin.site.register(Operateur)
admin.site.register(Incident)
