"""CLI entrypoint comparing exact and heuristic Travelling Salesman solvers."""

from __future__ import annotations

from pathlib import Path

from tsp.benchmarks import compare_solvers, format_comparison_table
from tsp.loader import generate_random_instance, load_instance_from_json


def run_demo() -> None:
    """Runs TSP benchmarks on both the sample JSON map and a synthetic instance."""
    sample_path = Path(__file__).parent / "data" / "cities.json"
    india_instance = load_instance_from_json(sample_path)
    india_tours = compare_solvers(india_instance, include_two_opt=True)
    print(format_comparison_table(india_instance, india_tours))
    print()

    random_instance = generate_random_instance(num_cities=10, seed=7)
    random_tours = compare_solvers(random_instance, include_two_opt=True)
    print(format_comparison_table(random_instance, random_tours))


if __name__ == "__main__":
    run_demo()
