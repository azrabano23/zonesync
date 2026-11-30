"""Candidate-edge counting and adjacency pruning for the ZoneSync benchtop.

Reproduces the numbers in the Conceptual Design Report:
  E = A*S + S*(S-1)  ->  19*24 + 24*23 = 1,008 candidate directed edges
  per-edge validation  ~ 1,764 h (74 days)
  batched by actuator  ~ 33 h

Run from the planner/ folder:
    python -m zonesync_planner.edges ../configs/benchtop.yaml
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations, permutations
from pathlib import Path

import yaml


@dataclass(frozen=True)
class Node:
    """A variable in the causal graph: an actuator or a sensed variable."""

    name: str
    kind: str  # "actuator" or "sensor"
    zones: frozenset[str]  # doors belong to two zones

    def __str__(self) -> str:
        return self.name


@dataclass(frozen=True)
class Edge:
    src: Node
    dst: Node

    @property
    def cross_zone(self) -> bool:
        return not (self.src.zones & self.dst.zones)

    def __str__(self) -> str:
        return f"{self.src} -> {self.dst}"


@dataclass
class Benchtop:
    zones: list[str]
    actuators: list[Node]
    sensors: list[Node]
    coupled: set[frozenset[str]]
    protocol: dict

    @classmethod
    def from_yaml(cls, path: str | Path) -> "Benchtop":
        cfg = yaml.safe_load(Path(path).read_text())
        zones = cfg["zones"]

        actuators = [
            Node(f"{z}.{a}", "actuator", frozenset([z]))
            for z in zones
            for a in cfg["actuators_per_zone"]
        ]
        actuators += [
            Node(name, "actuator", frozenset(pair))
            for name, pair in (cfg.get("doors") or {}).items()
        ]
        sensors = [
            Node(f"{z}.{s}", "sensor", frozenset([z]))
            for z in zones
            for s in cfg["sensors_per_zone"]
        ]

        coupled: set[frozenset[str]] = set()
        for kind in ("walls", "duct"):
            for pair in (cfg.get("coupling") or {}).get(kind) or []:
                coupled.add(frozenset(pair))
        # An open door also couples its two zones.
        for pair in (cfg.get("doors") or {}).values():
            coupled.add(frozenset(pair))

        return cls(zones, actuators, sensors, coupled, cfg.get("protocol", {}))

    # ------------------------------------------------------------------ edges
    def candidate_edges(self) -> list[Edge]:
        """All actuator->sensor and sensor->sensor directed edges."""
        a_to_s = [Edge(a, s) for a in self.actuators for s in self.sensors]
        s_to_s = [Edge(u, v) for u, v in permutations(self.sensors, 2)]
        return a_to_s + s_to_s

    def zones_coupled(self, z1: frozenset[str], z2: frozenset[str]) -> bool:
        if z1 & z2:
            return True
        return any(frozenset([a, b]) in self.coupled for a in z1 for b in z2)

    def adjacency_pruned(self, edges: list[Edge]) -> list[Edge]:
        """Adjacency prior: drop cross-zone edges between uncoupled zones."""
        return [e for e in edges if self.zones_coupled(e.src.zones, e.dst.zones)]

    # ------------------------------------------------------------------- cost
    @property
    def trials_per_test(self) -> int:
        p = self.protocol
        return p.get("screening_trials", 3) + p.get("confirmatory_trials", 4)

    @property
    def trial_hours(self) -> float:
        return self.protocol.get("trial_minutes", 15) / 60.0

    def per_edge_hours(self, n_edges: int) -> float:
        return n_edges * self.trials_per_test * self.trial_hours

    def batched_hours(self) -> float:
        """One actuator toggle tests all of that actuator's downstream edges."""
        return len(self.actuators) * self.trials_per_test * self.trial_hours

    def uncoupled_zone_pairs(self) -> list[tuple[str, str]]:
        return [
            (a, b)
            for a, b in combinations(self.zones, 2)
            if frozenset([a, b]) not in self.coupled
        ]


def summarize(bench: Benchtop) -> str:
    A, S = len(bench.actuators), len(bench.sensors)
    edges = bench.candidate_edges()
    pruned = bench.adjacency_pruned(edges)
    h_all = bench.per_edge_hours(len(edges))
    h_pruned = bench.per_edge_hours(len(pruned))
    h_batch = bench.batched_hours()

    lines = [
        f"Actuators A = {A}, sensed variables S = {S}",
        f"Candidate edges E = A*S + S(S-1) = {A * S} + {S * (S - 1)} = {len(edges)}",
        "",
        f"Per-edge validation:        {h_all:8.0f} h ({h_all / 24:.0f} days)",
        f"After adjacency prior:      {len(pruned):5d} edges, {h_pruned:8.0f} h ({h_pruned / 24:.0f} days)",
        f"Batched by actuator:        {h_batch:8.1f} h",
        f"Reduction vs. per-edge:     {h_all / h_batch:8.0f}x",
        "",
        f"Uncoupled zone pairs (pruned): {bench.uncoupled_zone_pairs() or 'none'}",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("config", help="path to benchtop.yaml")
    args = parser.parse_args()
    print(summarize(Benchtop.from_yaml(args.config)))


if __name__ == "__main__":
    main()
