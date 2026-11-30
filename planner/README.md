# planner/ · Owner: Azra · Branch: `azra/planner`

Budgeted causal validation for multiple coupled zones.

## What's here now

- `zonesync_planner/edges.py`: builds the candidate graph from `configs/benchtop.yaml`, applies the adjacency prior, and computes validation cost. It reproduces the design report's numbers (E = 1,008 edges, ~1,764 h per-edge, ~33 h batched).
- `tests/test_edges.py`: checks those numbers.

```bash
cd planner
pip install -r requirements.txt
python -m zonesync_planner.edges ../configs/benchtop.yaml
pytest
```

## Roadmap

1. **PolicyGRID reproduction (1 zone):** run [act-validate-adapt](https://github.com/taqiyaehsan/act-validate-adapt) on its own physical-testbed data, then on our node v0 data.
2. **Discovery on 4 zones:** PC, SAM, LLM prior, VARLiNGAM → merged candidate graph.
3. **Planner:**
   - [x] adjacency prior (`edges.py`)
   - [ ] lag prior: lagged cross-correlation to orient cross-zone edges and set observation windows
   - [ ] batching by actuator with Benjamini-Hochberg FDR across each batch
   - [ ] ranking by expected information gain per Wh and per comfort-minute
   - [ ] causal-bandit comparison
4. **Evaluation:** edge F1 vs. cumulative intervention hours for per-edge, batched, and ranked strategies (RQ2). Ground truth comes from `hardware/ground_truth/`.
5. **Change detection (stretch):** residual test on the validated model; re-test only the affected zone pair (RQ4).
