# gateway/ · Owner: Jesse · Branch: `jesse/gateway`

Runs on the Raspberry Pi 5. Logs every MQTT message, runs the experiment harness, and dispatches actuator commands through the safety envelope.

## What's here now

- `zonesync_gateway/logger.py`: subscribes to `zonesync/#` and appends readings to a tidy CSV (`ts, zone, kind, variable, value, test_id`). Swap to Parquet/SQLite once the format settles.
- `zonesync_gateway/fake_node.py`: publishes fake sensor data so the logger and dashboard can be built before hardware arrives.

```bash
# on a laptop, with Mosquitto installed (brew install mosquitto / apt install mosquitto)
mosquitto -v &
pip install -r requirements.txt
python -m zonesync_gateway.fake_node &
python -m zonesync_gateway.logger --out data/run.csv
```

## Roadmap

- [ ] Pi 5 image, Mosquitto broker, static IP, NTP
- [ ] Logger stores the actuator **state echo**, not only commands
- [ ] Data loader the planner can call: `load_run(path) -> pandas.DataFrame`
- [ ] Experiment harness: read a test plan (JSON from the planner), send commands, enforce `min_gap_s` / `stabilization_s`, tag readings with `test_id`
- [ ] Safety envelope (limits from `power/SAFETY.md`)
- [ ] Open dataset export (README, schema, door settings, ground truth)

The MQTT contract is in [`docs/ARCHITECTURE.md`](../docs/ARCHITECTURE.md).
