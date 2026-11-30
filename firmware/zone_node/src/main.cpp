// ZoneSync zone node v0: BME680 -> MQTT. Other sensors and actuators to follow.
// Topic contract: docs/ARCHITECTURE.md
#include <Arduino.h>
#include <WiFi.h>
#include <PubSubClient.h>
#include <ArduinoJson.h>
#include <Adafruit_BME680.h>
#include <time.h>
#include "secrets.h"

#ifndef ZONE_ID
#define ZONE_ID "A"
#endif

static const uint32_t PUBLISH_MS = 10000;

WiFiClient wifi;
PubSubClient mqtt(wifi);
Adafruit_BME680 bme;
uint32_t lastPublish = 0;

double nowSeconds() {
  struct timeval tv;
  gettimeofday(&tv, nullptr);
  return tv.tv_sec + tv.tv_usec / 1e6;
}

void publishReading(const char* variable, float value, const char* unit) {
  char topic[64];
  snprintf(topic, sizeof(topic), "zonesync/%s/sensor/%s", ZONE_ID, variable);
  JsonDocument doc;
  doc["ts"] = nowSeconds();
  doc["value"] = value;
  doc["unit"] = unit;
  doc["node"] = "node-" ZONE_ID;
  char buf[160];
  serializeJson(doc, buf);
  mqtt.publish(topic, buf);
}

void onCommand(char* topic, byte* payload, unsigned int len) {
  // TODO: parse zonesync/<zone>/cmd/<actuator>, drive output, publish state echo
}

void connectMqtt() {
  char statusTopic[48];
  snprintf(statusTopic, sizeof(statusTopic), "zonesync/%s/status", ZONE_ID);
  while (!mqtt.connected()) {
    if (mqtt.connect("node-" ZONE_ID, statusTopic, 1, true, "{\"online\":false}")) {
      char cmdTopic[48];
      snprintf(cmdTopic, sizeof(cmdTopic), "zonesync/%s/cmd/#", ZONE_ID);
      mqtt.subscribe(cmdTopic);
    } else {
      delay(2000);
    }
  }
}

void setup() {
  Serial.begin(115200);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  while (WiFi.status() != WL_CONNECTED) delay(500);
  configTime(0, 0, "pool.ntp.org");

  if (!bme.begin()) Serial.println("BME680 not found");
  bme.setTemperatureOversampling(BME680_OS_8X);
  bme.setHumidityOversampling(BME680_OS_2X);

  mqtt.setServer(MQTT_HOST, MQTT_PORT);
  mqtt.setCallback(onCommand);
}

void loop() {
  if (!mqtt.connected()) connectMqtt();
  mqtt.loop();

  if (millis() - lastPublish >= PUBLISH_MS) {
    lastPublish = millis();
    if (bme.performReading()) {
      publishReading("temp", bme.temperature, "C");
      publishReading("humidity", bme.humidity, "%");
    }
  }
}
