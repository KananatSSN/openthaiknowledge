"""ข้อ 11 — Layer 2 is the eighth from the top: 8 · 8.

``check`` builds the layers downwards; k is the layer."""
PARAMS = {'k': 2}
ANSWER = 64
VARIANTS = [{'k': 4}]


def solve(k=2):
    return (10 - k) ** 2


def check(k=2):
    cubes, grow = 1, 3
    for _ in range(9 - k):
        cubes, grow = cubes + grow, grow + 2
    return cubes

