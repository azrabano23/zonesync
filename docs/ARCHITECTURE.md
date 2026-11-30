# Architecture

## Data flow

```
zone nodes / meters ──MQTT──▶ gateway logger ──▶ data store ──▶ discovery + planner
                                    ▲                                   │
                                    │                                   ▼
actuators ◀──MQTT commands── experiment harness ◀── test plan / controller actions
                                                                        │
                                                                        ▼
                                                                    dashboard
```

1. **Baseline:** fixed schedule, scripted occupancy, 2 weeks of data.
2. **Learn:** discovery methods (PC, SAM, LLM prior, VARLiNGAM) vote on a candidate graph.
3. **Plan:** prune by adjacency and lag; batch and rank tests.
4. **Test:** toggle an actuator, watch all zones; keep edges that pass (3 screening + 4 confirmatory trials, t-test, FDR control).
5. **Control** on the validated graph (energy vs. comfort).
6. **Measure** Wh against the baseline at matched comfort. If structure changes (door opens), re-test only the affected zones (stretch).

## MQTT contract

**This is the interface between firmware, power, gateway and planner. Change it only by PR with everyone tagged.**

Broker: Mosquitto on the Pi gateway, port 1883, LAN only.

### Sensor readings (node → gateway)

Topic: `zonesync/<zone>/sensor/<variable>`

```json
{"ts": 1767225600.123, "value": 21.7, "unit": "C", "node": "node-a"}
```

- `<zone>`: `A`, `B`, `C`, `D` (as in `configs/benchtop.yaml`)
- `<variable>`: `temp`, `humidity`, `lux`, `mmwave_presence`, `pir_motion`, `co2` (zones with an SCD40), `power`
- `ts`: Unix seconds (float, UTC), from NTP-synced node clock
- Publish period: 10 s for environmental readings; presence/motion on change and every 10 s

### Actuator commands (gateway → node / power board)

Topic: `zonesync/<zone>/cmd/<actuator>`

```json
{"ts": 1767225600.0, "state": 1, "test_id": "T042", "reason": "test"}
```

- `<actuator>`: `heater`, `fan`, `led`, `plug`, or `door_<zone-pair>` / `vent`
- `state`: 0/1 for on/off, or 0–100 for duty cycle / servo position
- `test_id`: which planned test this belongs to (`null` for control actions)
- `reason`: `test`, `control`, `baseline`, `safety`

### Actuator state echo (node → gateway)

Topic: `zonesync/<zone>/state/<actuator>`, same payload with the applied `state`. The gateway logs the echo, not just the command, so we know what actually happened.

### Node health

Topic: `zonesync/<zone>/status`, `{"ts": ..., "rssi": -55, "uptime_s": 3600, "fw": "0.1.0"}` every 60 s, with an MQTT last-will of `{"online": false}`.

## Safety envelope (enforced in the gateway, and again in firmware)

- Zone temperature hard limits (e.g. 15–35 °C on the benchtop): heater forced off above the limit
- Heater duty-cycle cap and minimum off-time
- Max one active test per actuator; min 300 s between interventions, 600 s stabilization window (from GRID)
- Values to be finalized by Ryan in `power/SAFETY.md`
