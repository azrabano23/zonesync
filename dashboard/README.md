# dashboard/ · Owner: Amiran · Branch: `amiran/firmware`

Live view for demos and Expo.

## v1 (mid-Feb)
- Live readings per zone (temperature, occupancy, power)
- Which test is running and on which actuator
- Wh used vs. baseline

## v2 (Apr)
- Current validated causal graph (edges kept / dropped)
- F1 vs. intervention-hours curve as tests run
- Door state and change-detection alerts (stretch)

Build against `gateway/zonesync_gateway/fake_node.py` until hardware is up. Grafana + MQTT, Streamlit, or a small web app are all fine; pick whatever gets v1 done fastest and note the choice here.
