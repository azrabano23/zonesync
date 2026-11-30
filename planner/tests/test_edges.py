from pathlib import Path

import pytest

from zonesync_planner.edges import Benchtop

CONFIG = Path(__file__).resolve().parents[2] / "configs" / "benchtop.yaml"


@pytest.fixture
def bench() -> Benchtop:
    return Benchtop.from_yaml(CONFIG)


def test_counts_match_design_report(bench):
    assert len(bench.actuators) == 19
    assert len(bench.sensors) == 24
    assert len(bench.candidate_edges()) == 1008


def test_validation_cost_matches_design_report(bench):
    assert bench.per_edge_hours(1008) == pytest.approx(1764)
    assert bench.batched_hours() == pytest.approx(33.25)


def test_adjacency_prior_drops_only_uncoupled_cross_zone_edges(bench):
    edges = bench.candidate_edges()
    kept = bench.adjacency_pruned(edges)
    assert len(kept) < len(edges)
    for e in set(edges) - set(kept):
        assert e.cross_zone
        assert not bench.zones_coupled(e.src.zones, e.dst.zones)


def test_diagonal_zones_are_uncoupled_in_default_layout(bench):
    assert set(bench.uncoupled_zone_pairs()) == {("A", "D"), ("B", "C")}
