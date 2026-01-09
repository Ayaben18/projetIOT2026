# projet/urls.py

from django.contrib import admin
from django.urls import path, include
from django.urls import path
from .views import post_measurement
from DHT import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('', include('DHT.urls')),
        path('api/post/', post_measurement, name='post_measurement'),

]
