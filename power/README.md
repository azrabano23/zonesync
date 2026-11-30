# power/ · Owner: Ryan · Branch: `ryan/power`

Power distribution, actuator drivers, metering, the 24 VAC demo, and the safety review.

## Scope
- 12 V supply sizing and fusing for 4× PTC heater, 4× fan, LED strips, servos
- MOSFET driver board(s): heater, fan, LED per zone; servo control for doors/vent
- INA226 per 12 V branch → per-load energy; calibrate against a check meter (target within 5%)
- Kasa KP125M smart plugs for 120 V plug loads (python-kasa), **no mains wiring**
- 24 VAC relay board on R/W/Y/G thermostat terminals (rooftop-unit demo)

## Roadmap
- [ ] Power budget + driver schematic (Dec)
- [ ] One heater + fan + INA226 on the bench (mid-Jan)
- [ ] All 4 zones powered and metered (mid-Feb)
- [ ] 24 VAC relay demo (Mar)
- [ ] Finalize safety limits in `SAFETY.md` and review with advisor
