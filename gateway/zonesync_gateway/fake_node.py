"""Publish fake readings for zones A-D so software can be built before hardware."""

from __future__ import annotations

import argparse
import json
import math
import random
import time

import paho.mqtt.client as mqtt

ZONES = ["A", "B", "C", "D"]


def reading(zone: str, t: float) -> dict[str, float]:
    phase = ZONES.index(zone)
    return {
        "temp": 21 + 1.5 * math.sin(t / 600 + phase) + random.gauss(0, 0.05),
        "humidity": 40 + random.gauss(0, 0.5),
        "lux": max(0.0, 300 + random.gauss(0, 10)),
        "mmwave_presence": float(random.random() < 0.3),
        "pir_motion": float(random.random() < 0.1),
        "power": 5 + random.gauss(0, 0.2),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default="localhost")
    ap.add_argument("--period", type=float, default=10.0)
    args = ap.parse_args()

    client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
    client.connect(args.host, 1883)
    client.loop_start()
    while True:
        now = time.time()
        for zone in ZONES:
            for var, val in reading(zone, now).items():
                client.publish(
                    f"zonesync/{zone}/sensor/{var}",
                    json.dumps({"ts": now, "value": round(val, 3), "node": f"fake-{zone}"}),
                )
        time.sleep(args.period)


if __name__ == "__main__":
    main()
