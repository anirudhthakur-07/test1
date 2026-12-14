"""Core data models for Travelling Salesman Problem instances and solutions."""

from __future__ import annotations

import math
from dataclasses import dataclass, field


@dataclass(frozen=True)
class City:
    """Represents a node on a 2D Euclidean plane."""

    name: str
    x: float
    y: float

    def distance_to(self, other: City) -> float:
        """Computes Euclidean distance to another city."""
        return math.hypot(self.x - other.x, self.y - other.y)


@dataclass
class Tour:
    """Represents a candidate Hamiltonian cycle over a TSPInstance."""

    route: list[int]
    total_distance: float
    solver_name: str
    runtime_ms: float = 0.0
    notes: str = ""

    def format_route(self, cities: list[City]) -> str:
        """Formats a route of indices into human-readable city names."""
        if not self.route:
            return "(empty)"
        names = [cities[idx].name for idx in self.route]
        names.append(cities[self.route[0]].name)
        return " -> ".join(names)


@dataclass
class TSPInstance:
    """Stores cities and a precomputed symmetric distance matrix."""

    cities: list[City]
    name: str = "custom"
    distance_matrix: list[list[float]] = field(init=False)

    def __post_init__(self) -> None:
        if len(self.cities) < 2:
            raise ValueError("TSPInstance requires at least 2 cities.")
        self.distance_matrix = self._build_distance_matrix()

    @property
    def num_cities(self) -> int:
        """Returns total number of cities in the instance."""
        return len(self.cities)

    def _build_distance_matrix(self) -> list[list[float]]:
        """Precomputes pairwise Euclidean distances between all cities."""
        n = len(self.cities)
        matrix = [[0.0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                dist = self.cities[i].distance_to(self.cities[j])
                matrix[i][j] = dist
                matrix[j][i] = dist
        return matrix

    def distance(self, i: int, j: int) -> float:
        """Returns cached distance between city index i and city index j."""
        return self.distance_matrix[i][j]

    def calculate_tour_distance(self, route: list[int]) -> float:
        """Computes total round-trip cost of a cycle returning to route[0]."""
        if len(route) != self.num_cities:
            raise ValueError(
                f"Route length {len(route)} does not match city count {self.num_cities}."
            )
        total = 0.0
        for idx in range(len(route)):
            src = route[idx]
            dst = route[(idx + 1) % len(route)]
            total += self.distance(src, dst)
        return total

    def is_valid_tour(self, route: list[int]) -> bool:
        """Validates that a route visits every city index exactly once."""
        return len(route) == self.num_cities and set(route) == set(
            range(self.num_cities)
        )
