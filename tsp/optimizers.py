"""Local search optimizers for improving heuristic TSP tours."""

from __future__ import annotations

import time

from tsp.models import Tour, TSPInstance


def two_opt_improve(
    instance: TSPInstance,
    initial_tour: Tour,
    max_iterations: int = 500,
) -> Tour:
    """Improves a tour by repeatedly reversing segments that shorten total distance."""
    started = time.perf_counter()
    route = list(initial_tour.route)
    best_cost = instance.calculate_tour_distance(route)
    n = len(route)
    swaps = 0
    iteration = 0

    improved = True
    while improved and iteration < max_iterations:
        improved = False
        iteration += 1
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                candidate = route[:i] + list(reversed(route[i : j + 1])) + route[j + 1 :]
                cost = instance.calculate_tour_distance(candidate)
                if cost + 1e-9 < best_cost:
                    route = candidate
                    best_cost = cost
                    swaps += 1
                    improved = True
                    break
            if improved:
                break

    total_ms = initial_tour.runtime_ms + (time.perf_counter() - started) * 1000.0
    return Tour(
        route=route,
        total_distance=best_cost,
        solver_name=f"{initial_tour.solver_name} + 2-Opt",
        runtime_ms=total_ms,
        notes=f"{swaps} improving 2-opt swap(s)",
    )
