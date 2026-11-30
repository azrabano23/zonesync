"""Log every zonesync/# MQTT message to a tidy CSV.

Topic format (see docs/ARCHITECTURE.md):
    zonesync/<zone>/<kind>/<name>   kind in {sensor, cmd, state}
    zonesync/<zone>/status
"""

from __future__ import annotations

import argparse
import csv
import json
import time
from pathlib import Path

import paho.mqtt.client as mqtt

FIELDS = ["ts", "rx_ts", "zone", "kind", "variable", "value", "test_id", "topic"]


def parse(topic: str, payload: bytes) -> dict | None:
    parts = topic.split("/")
    if len(parts) < 3 or parts[0] != "zonesync":
        return None
    try:
        msg = json.loads(payload)
    except json.JSONDecodeError:
        return None
    zone, kind = parts[1], parts[2]
    variable = parts[3] if len(parts) > 3 else ""
    value = msg.get("value", msg.get("state"))
    return {
        "ts": msg.get("ts"),
        "rx_ts": time.time(),
        "zone": zone,
        "kind": kind,
        "variable": variable,
        "value": value if kind != "status" else json.dumps(msg),
        "test_id": msg.get("test_id"),
        "topic": topic,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default="localhost")
    ap.add_argument("--port", type=int, default=1883)
    ap.add_argument("--out", default="data/run.csv")
    args = ap.parse_args()

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    new = not out.exists()
    f = out.open("a", newline="")
    writer = csv.DictWriter(f, fieldnames=FIELDS)
    if new:
        writer.writeheader()

    def on_message(_client, _userdata, msg):
        row = parse(msg.topic, msg.payload)
        if row:
            writer.writerow(row)
            f.flush()

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.on_message = on_message
    client.connect(args.host, args.port)
    client.subscribe("zonesync/#")
    print(f"Logging zonesync/# from {args.host}:{args.port} to {out}")
    client.loop_forever()


if __name__ == "__main__":
    main()
