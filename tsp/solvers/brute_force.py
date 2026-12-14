"""Exact brute-force Travelling Salesman Problem solver."""

from __future__ import annotations

import itertools
import time

from tsp.models import Tour, TSPInstance
from tsp.solvers.base import TSPSolver


class BruteForceSolver(TSPSolver):
    """Evaluates every unique cycle starting at city 0 in O((n - 1)!) time."""

    def __init__(self, max_cities: int = 10) -> None:
        self.max_cities = max_cities

    @property
    def name(self) -> str:
        return "Brute Force (Exact)"

    def solve(self, instance: TSPInstance) -> Tour:
        """Finds the globally optimal tour by enumerating all permutations."""
        if instance.num_cities > self.max_cities:
            raise ValueError(
                f"Brute force supports at most {self.max_cities} cities "
                f"(got {instance.num_cities})."
            )

        started = time.perf_counter()
        best_route: list[int] = list(range(instance.num_cities))
        best_cost = instance.calculate_tour_distance(best_route)

        # Fix city 0 as origin to eliminate rotational duplicates.
        for perm in itertools.permutations(range(1, instance.num_cities)):
            candidate = [0, *perm]
            cost = instance.calculate_tour_distance(candidate)
            if cost < best_cost:
                best_cost = cost
                best_route = candidate

        elapsed_ms = (time.perf_counter() - started) * 1000.0
        return Tour(
            route=best_route,
            total_distance=best_cost,
            solver_name=self.name,
            runtime_ms=elapsed_ms,
            notes="Exact O((n-1)!) search",
        )
