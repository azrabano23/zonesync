# Work Split

Each person owns one lane, one folder, and one branch. You can help anywhere, but the owner has final say in their folder and reviews PRs that touch it.

Interfaces between lanes are defined in [`ARCHITECTURE.md`](ARCHITECTURE.md) (MQTT topics) and [`../configs/benchtop.yaml`](../configs/benchtop.yaml) (zones, sensors, actuators). **If you need to change either one, open a PR and tag everyone.** Those two files are the contract that lets us work in parallel.

---

## Azra Bano (POC): Research and ML
**Branch:** `azra/planner` · **Folders:** `planner/`, `experiments/`

- Reproduce PolicyGRID on 1 zone using the released code (match the paper's single-room result)
- Candidate graph generation for multiple zones (discovery methods: PC, SAM, LLM prior, VARLiNGAM)
- **Budgeted validation planner:** adjacency prior, lag prior, actuator batching with FDR control, ranking by information gain per Wh / comfort-minute, causal-bandit comparison
- Experiment design and protocols (RQ1–RQ4), F1-vs-intervention-hours curves
- Change detection (stretch): residual test, re-test only the affected zone pair
- Advisor liaison with Prof. Ortiz; owns the research write-up and paper draft

**Milestones**
- [ ] Dec: edge-count and adjacency-pruning tools working on `benchtop.yaml` (started in this repo)
- [ ] Mid Jan: PolicyGRID 1-zone reproduction runs on our hardware's data
- [ ] Early Mar: discovery on 4-zone baseline data
- [ ] Early Apr: planner validated, F1-vs-hours curves for per-edge vs. batched vs. ranked
- [ ] Apr: closed-loop control on the validated graph

## Jesse Sawhney: Data and ML Infrastructure
**Branch:** `jesse/gateway` · **Folder:** `gateway/`

- Raspberry Pi 5 setup (OS image, Mosquitto MQTT broker, networking)
- MQTT logger: subscribe to all `zonesync/#` topics, store to Parquet/SQLite with timestamps
- Data format the planner can load (one tidy table: `ts, zone, variable, value`)
- **Experiment harness:** take a test plan from the planner, send actuator commands, enforce stabilization windows, log which test was running when
- Actuation dispatch with the safety envelope (temperature, duty-cycle, test-rate limits) from Ryan
- Open dataset export at the end

**Milestones**
- [ ] Dec: logger running on a laptop against a fake node publisher
- [ ] Mid Jan: Pi gateway logging real node v0 data
- [ ] Mid Feb: experiment harness runs scripted test sequences on the benchtop
- [ ] Mar: 2-week baseline dataset collected and cleaned

## Ryan Kuran: Power, Actuation, Metering, Safety
**Branch:** `ryan/power` · **Folder:** `power/`

- 12 V power distribution for heaters, fans, LEDs, servos (supply sizing, fusing)
- MOSFET driver boards for PTC heaters, fans and LED strips; servo control
- INA226 per-branch metering and calibration against a check meter
- Kasa KP125M smart plugs for 120 V loads (no mains wiring)
- 24 VAC relay demo on R/W/Y/G thermostat terminals
- Safety envelope limits and the safety review; owns `power/SAFETY.md`
- Power Edison connection: demand-response angle

**Milestones**
- [ ] Dec: power budget and driver schematic; safety checklist drafted
- [ ] Mid Jan: one heater + fan + INA226 working on the bench
- [ ] Mid Feb: all 4 zones powered and metered, energy readings within 5% of the check meter
- [ ] Mar: 24 VAC relay demo

## Evan Luu: Benchtop, Wiring, PCB, Parts
**Branch:** `evan/hardware` · **Folder:** `hardware/`

- 4-zone XPS foam benchtop (2×2 grid): shared walls, shared supply duct, 3 servo doors, servo vent "window"
- Writes down the **true causal graph for each door setting** before experiments (`hardware/ground_truth/`)
- Wiring diagrams; node PCB or perfboard layout (KiCad); enclosures
- Parts list / BOM and ordering (phased); tracks budget against the $1,466 estimate
- JB&B connection: industry mentor, building HVAC data

**Milestones**
- [ ] Dec: final BOM in `hardware/bom.csv`, first parts order placed
- [ ] Mid Jan: benchtop shell built, one zone instrumented
- [ ] Mid Feb: all 4 zones built and wired (**milestone: benchtop running**)
- [ ] Feb: ground-truth graphs written for every door setting

## Amiran Tchitchueishvili: Firmware, Dashboard, LLM Module
**Branch:** `amiran/firmware` · **Folders:** `firmware/`, `dashboard/`

- ESP32-C6 zone node firmware: BME680, LD2410C mmWave, AM312 PIR, VEML7700, SCD40 (2 zones)
- Publishes sensor readings and accepts actuator commands per the MQTT contract
- OTA updates, reconnect logic, ≥95% data delivery over 7 days
- Dashboard: live readings, current validated graph, tests running, Wh saved
- LLM experiment-design module / LLM-agent baseline (stretch): an agent gets the same sensors, actuators and test budget as the planner

**Milestones**
- [ ] Dec: node v0 reading BME680 and publishing to MQTT
- [ ] Mid Jan: all sensors on node v0, actuator command handling
- [ ] Mid Feb: 5 nodes flashed and running on the benchtop; dashboard v1
- [ ] Apr: LLM-agent baseline (stretch)

---

## Shared deliverables

| Deliverable | Due | Lead | Everyone does |
|---|---|---|---|
| Round I presentation | Nov 30 – Dec 4 | Azra | Own slides |
| Statement of Work | Nov 30 | Azra | Review |
| Project Cost (individual) | Nov 30 | Each person | Own submission, no collaboration |
| Conceptual Design Report | **Dec 10** (internal freeze Dec 8) | Azra | Reread your section |
| Round II presentation / spring reports | TBD | Rotate | Own lane |
| Final report, poster, Expo | May | Azra | Own lane |

## Weekly rhythm

- **Monday:** 15-minute standup (what you did, what's next, what's blocking you)
- **Push to your branch at least once a week**, even if it's notes or a half-working script
- **PR into `main`** when something works end to end; one other person reviews
