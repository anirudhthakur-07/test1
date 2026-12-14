"""Greedy nearest-neighbor heuristic solver for TSP."""

from __future__ import annotations

import time

from tsp.models import Tour, TSPInstance
from tsp.solvers.base import TSPSolver


class NearestNeighborSolver(TSPSolver):
    """Constructs a tour greedily by always visiting the closest unvisited city."""

    def __init__(self, start_city: int = 0, multi_start: bool = False) -> None:
        self.start_city = start_city
        self.multi_start = multi_start

    @property
    def name(self) -> str:
        return (
            "Nearest Neighbor (Multi-Start)"
            if self.multi_start
            else "Nearest Neighbor (Greedy)"
        )

    def _build_from_start(self, instance: TSPInstance, origin: int) -> list[int]:
        """Builds a single greedy tour starting from the given origin index."""
        n = instance.num_cities
        unvisited = set(range(n))
        route = [origin]
        unvisited.remove(origin)

        current = origin
        while unvisited:
            next_city = min(unvisited, key=lambda city: instance.distance(current, city))
            route.append(next_city)
            unvisited.remove(next_city)
            current = next_city
        return route

    def solve(self, instance: TSPInstance) -> Tour:
        """Runs single-start or multi-start greedy nearest-neighbor construction."""
        started = time.perf_counter()
        origins = (
            range(instance.num_cities) if self.multi_start else (self.start_city,)
        )

        best_route: list[int] = []
        best_cost = float("inf")
        for origin in origins:
            route = self._build_from_start(instance, origin)
            cost = instance.calculate_tour_distance(route)
            if cost < best_cost:
                best_cost = cost
                best_route = route

        elapsed_ms = (time.perf_counter() - started) * 1000.0
        return Tour(
            route=best_route,
            total_distance=best_cost,
            solver_name=self.name,
            runtime_ms=elapsed_ms,
            notes="Greedy O(n^2) heuristic",
        )
