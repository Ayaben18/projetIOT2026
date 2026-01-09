from django.db import models


# =========================
# Capteur DHT11
# =========================
class Sensor(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)

    # Seuils (ex: frigo)
    min_temp = models.FloatField(default=2)
    max_temp = models.FloatField(default=8)

    def __str__(self):
        return f"{self.name} ({self.location})"


# =========================
# Mesures du capteur
# =========================
class Measurement(models.Model):
    sensor = models.ForeignKey(
        Sensor,
        on_delete=models.CASCADE,
        related_name="measurements"
    )
    temp = models.FloatField()
    hum = models.FloatField()
    dt = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.sensor.name} - {self.temp}°C / {self.hum}%"


# =========================
# Opérateur
# =========================
class Operateur(models.Model):
    nom = models.CharField(max_length=100)
    telephone = models.CharField(max_length=20)
    role_escalade = models.CharField(max_length=50)

    def __str__(self):
        return self.nom


# =========================
# Incident (Ticket)
# =========================
class Incident(models.Model):
    sensor = models.ForeignKey(
        Sensor,
        on_delete=models.CASCADE,
        related_name="incidents"
    )
    operateur = models.ForeignKey(
        Operateur,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    # Données au moment de l’incident
    temperature = models.FloatField(null=True, blank=True)
    humidite = models.FloatField(null=True, blank=True)

    description = models.CharField(
        max_length=255,
        default="Seuil de température dépassé"
    )

    # Dates
    depart = models.DateTimeField(auto_now_add=True)
    fin = models.DateTimeField(null=True, blank=True)

    # Accusé de réception
    accuse_reception = models.BooleanField(default=False)
    heure_accuse_reception = models.DateTimeField(null=True, blank=True)

    commentaire = models.TextField(blank=True)

    statut = models.CharField(
        max_length=20,
        choices=[
            ("ouvert", "Ouvert"),
            ("en_cours", "En cours"),
            ("clos", "Clos"),
        ],
        default="ouvert"
    )

    def __str__(self):
        return f"Incident #{self.id} - {self.sensor.name} ({self.statut})"


# =========================
# Audit Log (Traçabilité)
# =========================
class AuditLog(models.Model):
    action = models.CharField(max_length=100)
    auteur = models.CharField(max_length=100, default="Système")
    details = models.TextField(blank=True, null=True)
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.date} - {self.action}"
