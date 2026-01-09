#include <ESP8266WiFi.h>
#include <ESP8266HTTPClient.h>
#include <WiFiClient.h>
#include <DHT.h>

// ================= CONFIGURATION A CHANGER ICI =================
const char* ssid     = "Et@ehei";      // <<< VOTRE WIFI
const char* password = "eheio2023";    // <<< VOTRE MOT DE PASSE

// ⚠️ IMPORTANT : Remplacez l'IP ci-dessous par l'IP de VOTRE ordinateur sur le réseau WiFi.
// Exemple : "http://192.168.1.15:8000/api/post/"
// Utilisez la commande 'ipconfig' (Windows) ou 'ifconfig' (Mac/Linux) pour trouver votre IP.
const char* serverUrl = "http://10.9.10.75:8000/api/post/"; 

// Identifiant du capteur (doit correspondre à un 'Sensor' dans la base Django)
int sensorId = 1;
// ===============================================================

#define DHTPIN D1     
#define DHTTYPE DHT11
DHT dht(DHTPIN, DHTTYPE);

void setup() {
  Serial.begin(115200);
  dht.begin();
  WiFi.begin(ssid, password);

  Serial.println("\nConnexion au WiFi...");
  while (WiFi.status() != WL_CONNECTED) {
    delay(1000);
    Serial.print(".");
  }
  Serial.println("\nConnecté au WiFi !");
  Serial.print("Adresse IP ESP8266 : ");
  Serial.println(WiFi.localIP());
}

void loop() {
  // Pause entre les mesures (20 minutes demandé, ici 10 secondes pour tester)
  // Pour 20 minutes : delay(1200000);
  delay(10000); 

  float h = dht.readHumidity();
  float t = dht.readTemperature();

  // Vérification de la lecture
  if (isnan(h) || isnan(t)) {
    Serial.println("❌ Erreur lecture capteur DHT !");
    return;
  }

  Serial.print("🌡️ Temp: ");
  Serial.print(t);
  Serial.print("°C | 💧 Hum: ");
  Serial.print(h);
  Serial.println("%");

  if (WiFi.status() == WL_CONNECTED) {
    WiFiClient client;
    HTTPClient http;

    Serial.print("Envoi vers: ");
    Serial.println(serverUrl);
    
    http.begin(client, serverUrl);
    http.addHeader("Content-Type", "application/json");

    // Construction du JSON avec sensor_id
    String jsonPayload = "{\"sensor_id\": " + String(sensorId) + 
                         ", \"temp\": " + String(t) + 
                         ", \"hum\": " + String(h) + "}";
    
    int httpResponseCode = http.POST(jsonPayload);

    if (httpResponseCode > 0) {
      Serial.print("✅ Succès ! Code réponse: ");
      Serial.println(httpResponseCode);
      String payload = http.getString();
      Serial.println(payload);
    } else {
      Serial.print("❌ Erreur d'envoi: ");
      Serial.println(httpResponseCode);
    }
    http.end();
  } else {
    Serial.println("⚠️ WiFi déconnecté !");
  }
}
