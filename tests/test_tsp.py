"""Unit tests verifying TSP models, exact solvers, heuristics, and 2-opt."""

from __future__ import annotations

import math
from pathlib import Path

import pytest

from tsp.benchmarks import compare_solvers
from tsp.loader import generate_random_instance, load_instance_from_json
from tsp.models import City, TSPInstance
from tsp.optimizers import two_opt_improve
from tsp.solvers import BruteForceSolver, HeldKarpSolver, NearestNeighborSolver


def test_distance_matrix_is_symmetric() -> None:
    instance = generate_random_instance(num_cities=6, seed=1)
    for i in range(instance.num_cities):
        assert instance.distance(i, i) == 0.0
        for j in range(instance.num_cities):
            assert math.isclose(instance.distance(i, j), instance.distance(j, i))


def test_brute_force_matches_held_karp_optimal_cost() -> None:
    instance = generate_random_instance(num_cities=7, seed=19)
    bf_tour = BruteForceSolver().solve(instance)
    hk_tour = HeldKarpSolver().solve(instance)

    assert instance.is_valid_tour(bf_tour.route)
    assert instance.is_valid_tour(hk_tour.route)
    assert math.isclose(bf_tour.total_distance, hk_tour.total_distance, rel_tol=1e-9)


def test_two_opt_never_worsens_nearest_neighbor_tour() -> None:
    instance = generate_random_instance(num_cities=12, seed=5)
    greedy = NearestNeighborSolver().solve(instance)
    improved = two_opt_improve(instance, greedy)

    assert instance.is_valid_tour(improved.route)
    assert improved.total_distance <= greedy.total_distance + 1e-9


def test_load_sample_cities_json() -> None:
    sample_path = Path(__file__).resolve().parent.parent / "data" / "cities.json"
    instance = load_instance_from_json(sample_path)
    assert instance.num_cities == 8
    tours = compare_solvers(instance)
    assert len(tours) >= 4
    for tour in tours:
        assert instance.is_valid_tour(tour.route)


def test_instance_rejects_fewer_than_two_cities() -> None:
    with pytest.raises(ValueError, match="at least 2 cities"):
        TSPInstance(cities=[City(name="Solo", x=0.0, y=0.0)])
