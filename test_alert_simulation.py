import requests
import time
import random

# URL de l'API
url = 'http://127.0.0.1:8000/api/post/'

# ID du capteur (assurez-vous qu'il existe en BDD, ID 1 par défaut)
sensor_id = 1

print("--- Simulation d'Alerte ---")
print(f"Cible : {url}")

def send_data(temp, hum):
    payload = {
        'temp': temp,
        'hum': hum,
        'sensor_id': sensor_id
    }
    
    try:
        print(f"Envoi : Temp={temp}°C, Hum={hum}% ...", end=" ")
        response = requests.post(url, json=payload)
        
        if response.status_code == 201:
            print(f"[OK]. Réponse: {response.json()}")
        else:
            print(f"[ECHEC]. Code: {response.status_code}")
            print(response.text)
            
    except requests.exceptions.ConnectionError:
        print("[ERREUR] : Impossible de se connecter au serveur Django. Vérifiez qu'il est lancé (python manage.py runserver).")

# 1. Envoi de données normales
print("\n1. Test Normal (Pas d'alerte attendue)")
send_data(5.0, 50.0)
time.sleep(2)

# 2. Envoi de données ANORMALES (Trop chaud -> Alerte)
print("\n2. Test ALERTE CHAUDE (Alerte attendue : WhatsApp + Telegram + Email)")
send_data(12.0, 55.0)
time.sleep(2)

# 3. Envoi de données ANORMALES (Trop froid -> Alerte)
print("\n3. Test ALERTE FROIDE (Alerte attendue : WhatsApp + Telegram + Email)")
send_data(-1.0, 60.0)

print("\n--- Fin de la simulation ---")
