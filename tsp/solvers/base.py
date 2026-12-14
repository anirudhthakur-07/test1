"""Abstract base class for all TSP solver implementations."""

from __future__ import annotations

from abc import ABC, abstractmethod

from tsp.models import Tour, TSPInstance


class TSPSolver(ABC):
    """Unified interface implemented by exact and heuristic TSP algorithms."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Returns the display name of the algorithm."""

    @abstractmethod
    def solve(self, instance: TSPInstance) -> Tour:
        """Solves the given TSP instance and returns a Tour."""
