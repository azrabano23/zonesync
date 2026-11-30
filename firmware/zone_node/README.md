# firmware/zone_node/ · Owner: Amiran · Branch: `amiran/firmware`

ESP32-C6 zone node. Reads sensors, publishes to MQTT, and applies actuator commands, following the contract in [`docs/ARCHITECTURE.md`](../../docs/ARCHITECTURE.md).

## Hardware per node

| Part | Signal | Bus |
|---|---|---|
| BME680 | temp, humidity, gas/IAQ | I2C |
| HLK-LD2410C 24 GHz mmWave | stationary presence | UART |
| AM312 PIR | motion | GPIO |
| VEML7700 | light (lux) | I2C |
| SCD40 (2 zones only) | CO2 | I2C |

## Setup (PlatformIO)

```bash
cp include/secrets.h.example include/secrets.h   # fill in Wi-Fi + broker IP; never commit secrets.h
pio run -t upload -e zone_a
pio device monitor
```

ESPHome is a fine alternative if it gets us to working nodes faster. Decide by mid-December and note it here.

## Roadmap

- [ ] v0: BME680 → MQTT every 10 s with NTP timestamps
- [ ] LD2410C, PIR, VEML7700, SCD40
- [ ] Subscribe to `zonesync/<zone>/cmd/#`, drive outputs, publish `state` echo
- [ ] Local safety: heater off above the temperature limit, even if the gateway is down
- [ ] Status + last-will, reconnect logic, OTA
- [ ] 7-day soak test: ≥95% data delivery (goal G1)
