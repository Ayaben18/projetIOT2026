import requests
import time
import random

# URL de votre API (à adapter si vous n'êtes pas en local ou si le port change)
url = 'http://127.0.0.1:8000/api/post/'

# ID du capteur (doit exister dans votre base de données, par défaut 1)
sensor_id = 1

print(f"Démarrage de l'envoi de données vers {url} ...")

try:
    while True:
        # Génération de données aléatoires
        temp = round(random.uniform(10.0, 30.0), 1)  # Température entre 10 et 30
        hum = round(random.uniform(40.0, 80.0), 1)   # Humidité entre 40 et 80

        # Données à envoyer (payload JSON)
        payload = {
            'temp': temp,
            'hum': hum,
            'sensor_id': sensor_id
        }

        try:
            # Envoi de la requête POST
            response = requests.post(url, json=payload)
            
            # Vérification de la réponse
            if response.status_code == 201:  # ou 200 selon votre vue
                print(f"[Succès] T: {temp}°C, H: {hum}% -> Réponse: {response.text}")
            else:
                print(f"[Erreur] Code: {response.status_code}, Réponse: {response.text}")

        except requests.exceptions.RequestException as e:
            print(f"[Erreur de connexion] {e}")

        # Pause de 5 secondes avant le prochain envoi
        time.sleep(5)

except KeyboardInterrupt:
    print("\nArrêt du script.")
