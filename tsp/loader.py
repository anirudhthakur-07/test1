"""Loaders and synthetic dataset generators for TSP instances."""

from __future__ import annotations

import json
import random
from pathlib import Path

from tsp.models import City, TSPInstance


def load_instance_from_json(file_path: str | Path) -> TSPInstance:
    """Loads a TSPInstance from a JSON file containing city coordinates."""
    path = Path(file_path)
    raw = json.loads(path.read_text(encoding="utf-8"))
    cities = [
        City(name=str(item["name"]), x=float(item["x"]), y=float(item["y"]))
        for item in raw["cities"]
    ]
    return TSPInstance(cities=cities, name=str(raw.get("name", path.stem)))


def generate_random_instance(
    num_cities: int,
    seed: int = 42,
    coord_range: float = 100.0,
    name: str = "random",
) -> TSPInstance:
    """Generates a reproducible random Euclidean TSPInstance."""
    if num_cities < 2:
        raise ValueError("num_cities must be at least 2.")
    rng = random.Random(seed)
    cities = [
        City(
            name=f"C{i}",
            x=round(rng.uniform(0.0, coord_range), 2),
            y=round(rng.uniform(0.0, coord_range), 2),
        )
        for i in range(num_cities)
    ]
    return TSPInstance(cities=cities, name=f"{name}_{num_cities}")
