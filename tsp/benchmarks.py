"""Benchmark utilities for comparing exact and heuristic TSP solvers."""

from __future__ import annotations

from tsp.models import Tour, TSPInstance
from tsp.optimizers import two_opt_improve
from tsp.solvers import (
    BruteForceSolver,
    HeldKarpSolver,
    NearestNeighborSolver,
    TSPSolver,
)


def default_solvers(num_cities: int) -> list[TSPSolver]:
    """Selects appropriate exact and heuristic solvers based on instance size."""
    solvers: list[TSPSolver] = []
    if num_cities <= 10:
        solvers.append(BruteForceSolver())
    if num_cities <= 16:
        solvers.append(HeldKarpSolver())
    solvers.append(NearestNeighborSolver(start_city=0))
    solvers.append(NearestNeighborSolver(multi_start=True))
    return solvers


def compare_solvers(
    instance: TSPInstance,
    include_two_opt: bool = True,
) -> list[Tour]:
    """Runs default solvers on an instance and optionally applies 2-opt refinement."""
    results: list[Tour] = []
    for solver in default_solvers(instance.num_cities):
        tour = solver.solve(instance)
        results.append(tour)
        if include_two_opt and isinstance(solver, NearestNeighborSolver):
            results.append(two_opt_improve(instance, tour))
    return results


def format_comparison_table(instance: TSPInstance, tours: list[Tour]) -> str:
    """Formats solver benchmark metrics and optimality gaps as a readable table."""
    if not tours:
        return "No solver results."

    optimal_cost = min(t.total_distance for t in tours)
    lines = [
        f"Instance: {instance.name} ({instance.num_cities} cities)",
        "-" * 88,
        f"{'Solver':<38} {'Distance':>10} {'Gap':>8} {'Time (ms)':>10}  Notes",
        "-" * 88,
    ]
    for tour in tours:
        gap = (
            ((tour.total_distance - optimal_cost) / optimal_cost) * 100.0
            if optimal_cost > 0
            else 0.0
        )
        lines.append(
            f"{tour.solver_name:<38} "
            f"{tour.total_distance:>10.2f} "
            f"{gap:>7.2f}% "
            f"{tour.runtime_ms:>10.3f}  "
            f"{tour.notes}"
        )
    lines.append("-" * 88)
    best = min(tours, key=lambda t: t.total_distance)
    lines.append(f"Best Route: {best.format_route(instance.cities)}")
    return "\n".join(lines)
