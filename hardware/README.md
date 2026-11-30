# hardware/ · Owner: Evan · Branch: `evan/hardware`

4-zone benchtop, wiring, node PCB/enclosures, and the parts list.

## Benchtop

Four rooms in a 2×2 grid of 1" XPS foam: shared walls (conduction), a shared supply duct (shared air), three servo doors (A–B, A–C, B–D), and a servo vent as a "window". Each room has a 12 V PTC heater + fan, an LED strip, and a plug load. The layout must match `configs/benchtop.yaml`; update both together.

## Ground truth (most important output of this folder)

Before experiments start, write the **true causal graph for each door setting** in `ground_truth/` (one file per setting, e.g. `doors_all_closed.yaml`). The planner's accuracy is scored against these, so they must be written down **before** we see any results.

## Folders
- `bom.csv`: parts list and costs (target: recommended build ≈ $1,466 incl. 15% contingency)
- `wiring/`: wiring diagrams
- `pcb/`: KiCad project for the node board (or perfboard layout)
- `ground_truth/`: true graphs per door setting

## Roadmap
- [ ] Final BOM + first phased order (Dec)
- [ ] Benchtop shell, one zone instrumented (mid-Jan)
- [ ] All 4 zones built and wired (mid-Feb, **benchtop running**)
- [ ] Ground-truth graphs for every door setting
