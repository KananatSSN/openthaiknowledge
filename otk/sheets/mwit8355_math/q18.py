"""ข้อ 18 — a 20 × 30 m prism 10 m deep over a pyramid 1.5 m high on the same base: 6000 + 300 = 6300 m³; sand 2/7 of it is 1800 m³, and a truck
carries 5 × 20 = 100 m³ a day: 18 trucks.

The answer is the number of trucks. ``check`` sums thin horizontal slices.
"""

import math

PARAMS = {"w": 20.0, "l": 30.0, "hp": 1.5, "depth": 11.5, "frac": (2, 7), "load": 20.0, "trips": 5}
ANSWER = 18
VARIANTS = [{"trips": 3}, {"frac": (1, 3)}, {"depth": 8.5}]


def solve(w=20.0, l=30.0, hp=1.5, depth=11.5, frac=(2, 7), load=20.0, trips=5):  # noqa: E741
    V = w * l * (depth - hp) + w * l * hp / 3
    return math.ceil(V * frac[0] / frac[1] / (load * trips) - 1e-9)


def check(w=20.0, l=30.0, hp=1.5, depth=11.5, frac=(2, 7), load=20.0, trips=5):  # noqa: E741
    n = 20000
    dz = depth / n
    V = 0.0
    for i in range(n):
        z = (i + 0.5) * dz                        # from the top
        k = 1.0 if z <= depth - hp else (depth - z) / hp
        V += w * l * k * k * dz
    trucks, left = 0, V * frac[0] / frac[1]
    while left > 1e-6:
        left -= load * trips
        trucks += 1
    return trucks
