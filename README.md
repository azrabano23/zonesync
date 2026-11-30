# ZoneSync: Act Across Rooms

**Budgeted causal validation for low-cost multi-zone building retrofits.**
Rutgers ECE Capstone, team **SP27-55** · Advisor: Prof. Jorge Ortiz
Team: Azra Bano (POC), Amiran Tchitchueishvili, Evan Luu, Ryan Kuran, Jesse Sawhney

---

## The problem in one example

Offices A and B share a wall. On cold mornings A's heater runs longer, and heat leaks through the wall into B. A controller that learns from logged data sees "B warms up when A's heater runs" and concludes B's own heater barely matters. Then on a day A is empty, it cuts B's heat and B gets cold.

The correlation was real. The control path it suggested was not.

Most small commercial buildings have no automation at all, because wired building automation costs about $2.50–7.50 per sq ft. Cheap wireless sensors fix the cost, but they make the problem above worse: more rooms and more sensors means more fake cross-room correlations.

## What we're building

[PolicyGRID](https://github.com/taqiyaehsan/act-validate-adapt) (Ehsan, Xia, Ortiz, NeurIPS 2026) fixes this by having the controller **test its own causal model by acting**: briefly switch an actuator, watch what actually changes, and keep only the links that hold up. It has been shown physically in **one room**.

With multiple coupled rooms the number of possible links explodes. Our 4-zone benchtop has **1,008 candidate edges**; testing each one separately would take about **74 days** of experiments. ZoneSync adds:

1. **A low-cost wireless zone node** (ESP32-C6 + environmental, mmWave and PIR sensors) with automatic occupancy, which feeds the PolicyGRID pipeline.
2. **A 4-zone physical benchtop** with shared walls, a shared duct and servo-driven doors, so the true causal graph is known and switchable.
3. **A budgeted validation planner** that prunes by adjacency and thermal lag, batches tests by actuator, and ranks them by information per watt-hour and comfort-minute.
4. **Closed-loop control** on the validated graph, measured in watt-hours saved against a fixed schedule at matched comfort.
5. **An open multi-zone interventional dataset.**

**Targets:** under $75 per zone, at least 10× fewer intervention hours than per-edge testing at equal accuracy, and at least 15% measured energy savings.

## System at a glance

```
 4-zone foam benchtop                         Raspberry Pi 5 gateway
 ┌──────┬──────┐   zone nodes (ESP32-C6)      ┌───────────────────────────┐
 │  A   │  B   │ ──── Wi-Fi / MQTT ─────────▶ │ MQTT logger               │
 ├─door─┼─door─┤   meters (INA226, Kasa)      │ causal discovery          │──▶ dashboard
 │  C   │  D   │ ──────────────────────────▶  │ budgeted validation plan  │
 └──────┴──────┘                              │ controller + safety       │
        ▲                                     └─────────────┬─────────────┘
        └──── heaters, fans, LEDs, servo doors/vent ◀───────┘ commands
```

See [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) for the full design and the MQTT topic contract every subsystem must follow.

## Repo layout

| Folder | What lives here | Owner |
|---|---|---|
| [`planner/`](planner/) | Candidate graph, adjacency/lag priors, batching, test ranking, PolicyGRID integration | Azra |
| [`gateway/`](gateway/) | MQTT logger, data storage, experiment harness, actuation dispatch | Jesse |
| [`firmware/zone_node/`](firmware/zone_node/) | ESP32-C6 firmware for zone nodes | Amiran |
| [`dashboard/`](dashboard/) | Live graph, test progress, Wh saved | Amiran |
| [`hardware/`](hardware/) | Benchtop build, wiring diagrams, node PCB, enclosures, BOM | Evan |
| [`power/`](power/) | Actuator drivers, metering, 24 VAC demo, safety review | Ryan |
| [`configs/`](configs/) | Shared benchtop description (zones, adjacency, actuators, sensors) | Shared |
| [`experiments/`](experiments/) | Experiment protocols and run logs | Shared |
| [`docs/`](docs/) | Architecture, work split, meeting notes | Shared |

## Who does what

The full split with milestones is in [`docs/WORK_SPLIT.md`](docs/WORK_SPLIT.md).

| Member | Lane | Branch |
|---|---|---|
| **Azra Bano** (POC) | Research and ML: PolicyGRID reproduction, multi-zone validation planner, experiment design; advisor liaison | `azra/planner` |
| **Jesse Sawhney** | Data and ML infrastructure: gateway, data pipeline, experiment harness | `jesse/gateway` |
| **Ryan Kuran** | Power, actuation, metering, safety review | `ryan/power` |
| **Evan Luu** | Benchtop build, wiring diagrams, node PCB and enclosures, parts list | `evan/hardware` |
| **Amiran Tchitchueishvili** | Node firmware, dashboard, LLM experiment-design module | `amiran/firmware` |

## Getting started

```bash
git clone https://github.com/azrabano23/zonesync.git
cd zonesync
git checkout <your-branch>          # e.g. azra/planner

# planner (Python 3.10+)
cd planner
pip install -r requirements.txt
python -m zonesync_planner.edges ../configs/benchtop.yaml   # 1,008 edges, 74 days vs 33 h
pytest
```

Read [`CONTRIBUTING.md`](CONTRIBUTING.md) before your first push.

## Timeline

| Dates | Phase |
|---|---|
| Nov 16 – Dec 10 | Design, Round I presentation, SOW, Conceptual Design Report (due Dec 10) |
| Dec – early Jan | Order parts (phased) |
| Dec – mid Jan | Bring-up: 1-zone PolicyGRID reproduction, node v0 |
| mid Jan – mid Feb | Build nodes, benchtop, metering, dashboard (**milestone: benchtop running**) |
| mid Feb – early Mar | Baseline (fixed schedule) + causal discovery |
| Mar – early Apr | Validation research: planner (**milestone: planner validated**) |
| late Mar – mid Apr | Closed-loop control + energy savings |
| Mar – Apr | Stretch goals (change detection, thermal array, servo presser, on-device vision, LLM-agent baseline) |
| mid Apr – May | Final report, poster, Expo |

## Safety

The benchtop runs on **12 V / 24 V DC only**. No student work on 120 V mains wiring: 120 V loads are switched only through UL-listed smart plugs. See [`power/SAFETY.md`](power/SAFETY.md).

## Built on

- [act-validate-adapt / PolicyGRID](https://github.com/taqiyaehsan/act-validate-adapt) (MIT), Ehsan, Xia, Ortiz
- GRID: causal discovery for building systems ([arXiv 2509.16397](https://arxiv.org/abs/2509.16397))
- ESPHome / ESP-IDF, python-kasa, pythermalcomfort, KiCad, Brick schema
