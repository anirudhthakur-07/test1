"""Held-Karp dynamic programming solver using bitmask state compression."""

from __future__ import annotations

import math
import time

from tsp.models import Tour, TSPInstance
from tsp.solvers.base import TSPSolver


class HeldKarpSolver(TSPSolver):
    """Exact bitmask DP TSP solver running in O(n^2 * 2^n) time."""

    def __init__(self, max_cities: int = 16) -> None:
        self.max_cities = max_cities

    @property
    def name(self) -> str:
        return "Held-Karp DP (Exact)"

    def solve(self, instance: TSPInstance) -> Tour:
        """Computes the globally optimal tour via subset DP and backtracking."""
        n = instance.num_cities
        if n > self.max_cities:
            raise ValueError(
                f"Held-Karp supports at most {self.max_cities} cities (got {n})."
            )

        started = time.perf_counter()
        # dp[(mask, end)] = (min_cost, previous_city)
        dp: dict[tuple[int, int], tuple[float, int]] = {}
        for city in range(1, n):
            dp[(1 << city, city)] = (instance.distance(0, city), 0)

        for subset_size in range(2, n):
            for mask in range(1 << n):
                if (mask & 1) or mask.bit_count() != subset_size:
                    continue
                for end in range(1, n):
                    if not (mask & (1 << end)):
                        continue
                    prev_mask = mask ^ (1 << end)
                    best_cost = math.inf
                    best_prev = -1
                    for prev in range(1, n):
                        if not (prev_mask & (1 << prev)):
                            continue
                        prev_cost, _ = dp[(prev_mask, prev)]
                        candidate = prev_cost + instance.distance(prev, end)
                        if candidate < best_cost:
                            best_cost = candidate
                            best_prev = prev
                    dp[(mask, end)] = (best_cost, best_prev)

        full_mask = ((1 << n) - 1) ^ 1
        best_total = math.inf
        last_city = -1
        for end in range(1, n):
            sub_cost, _ = dp[(full_mask, end)]
            total = sub_cost + instance.distance(end, 0)
            if total < best_total:
                best_total = total
                last_city = end

        # Reconstruct optimal route backwards.
        route_rev: list[int] = []
        mask = full_mask
        current = last_city
        while current != 0:
            route_rev.append(current)
            _, prev = dp[(mask, current)]
            mask ^= 1 << current
            current = prev
        route_rev.append(0)
        route = list(reversed(route_rev))

        elapsed_ms = (time.perf_counter() - started) * 1000.0
        return Tour(
            route=route,
            total_distance=instance.calculate_tour_distance(route),
            solver_name=self.name,
            runtime_ms=elapsed_ms,
            notes="Exact O(n^2 * 2^n) bitmask DP",
        )
