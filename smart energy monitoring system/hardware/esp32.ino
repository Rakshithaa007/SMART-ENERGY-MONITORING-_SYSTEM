const int sensorPin = 34;  

void setup() {
  Serial.begin(115200);
}

void loop() {
  int sensorValue = analogRead(sensorPin);
  float voltage = sensorValue * (3.3 / 4095.0);
  
  Serial.print("Voltage: ");
  Serial.println(voltage);
  
  delay(2000);
}