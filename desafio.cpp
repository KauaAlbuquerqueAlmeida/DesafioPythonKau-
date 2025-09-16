// Nomes: Kauã de Albuquerque Almeida, Matheus Villar e Miguel Borges
#include "DHT.h"

#define DHTPIN 2   
#define DHTTYPE DHT11 
int led = 3;


DHT dht(DHTPIN, DHTTYPE);

void setup() {
  pinMode(led, OUTPUT);
  Serial.begin(9600);
  dht.begin();
}

void loop() {
  float t = dht.readTemperature(); 

  if (isnan(t)) { 
    Serial.println("Erro ao ler o sensor!");
    
  } else {
    Serial.print("Temperatura: ");
    Serial.print(t);
    Serial.println(" *C");

    
    if (t > 30) {
      digitalWrite(led, HIGH);
    } else {
      digitalWrite(led, LOW);
    }
  }

  delay(2000); 
}