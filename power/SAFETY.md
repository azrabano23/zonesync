# Safety · Owner: Ryan

## Rules
1. Benchtop actuators run on **12 V / 24 V DC only**.
2. **No student work on 120 V mains wiring.** 120 V loads are switched only through UL-listed smart plugs.
3. Every 12 V branch is fused.
4. PTC heaters are self-limiting, but firmware and gateway still enforce temperature limits.
5. Nothing runs unattended until the safety envelope has been tested.

## Safety envelope (draft values; finalize before the first closed-loop run)

| Limit | Value | Enforced in |
|---|---|---|
| Max zone temperature | 35 °C | firmware + gateway |
| Min zone temperature | 15 °C | gateway |
| Heater max duty cycle | TBD % | firmware + gateway |
| Heater min off-time | TBD s | firmware |
| Min time between interventions | 300 s | gateway |
| Stabilization window | 600 s | gateway |
| Max concurrent tests per actuator | 1 | gateway |

## Checklist before powering the full benchtop
- [ ] Supply rated with ≥25% headroom over the worst-case load
- [ ] Fuses installed and labeled
- [ ] Over-temperature cutoff tested on each zone
- [ ] Gateway-down test: heaters turn off when MQTT drops
- [ ] Advisor sign-off
