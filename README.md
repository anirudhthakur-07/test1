# Travelling Salesman Problem (TSP) — DSA Benchmark

A modular Python implementation of the **Travelling Salesman Problem (TSP)** comparing exact and heuristic algorithms with benchmarking and local-search optimization.

## Project Structure

```text
├── main.py                      # CLI benchmark entrypoint
├── data/
│   └── cities.json              # Sample 8-city coordinate dataset
├── tsp/
│   ├── models.py                # City, Tour, and TSPInstance distance matrix
│   ├── loader.py                # JSON dataset loader & synthetic generator
│   ├── optimizers.py            # 2-Opt local search refinement
│   ├── benchmarks.py            # Solver runner & comparison table formatter
│   └── solvers/
│       ├── base.py              # Abstract TSPSolver interface
│       ├── brute_force.py       # Exact O((n-1)!) permutation solver
│       ├── held_karp.py         # Exact O(n^2 * 2^n) bitmask DP solver
│       └── nearest_neighbor.py  # Greedy O(n^2) & multi-start heuristic
└── tests/
    └── test_tsp.py              # pytest verification suite
```

## Quick Start

Run the benchmark demo (uses Python standard library only):

```bash
python main.py
```

Run tests:

```bash
pip install -r requirements.txt
pytest -v
```
