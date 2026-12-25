"""ข้อ 10 — the foci are (±1, 0) and b = 1, so E is x²/2 + y² = 1, which holds (1, −√2/2).

E passes through (0, ``b``). The answer lists the points on E. ``check`` adds the distances to the foci."""
import math

PARAMS = {'b': 1}
ANSWER = (1,)
VARIANTS = [{'b': math.sqrt(1 + math.sqrt(3))}, {'b': math.sqrt((1 + math.sqrt(17)) / 8)}, {'b': math.sqrt((3 + math.sqrt(57)) / 8)}]
YS = (-math.sqrt(2) / 2, math.sqrt(2), -0.5, math.sqrt(3) / 2)


def solve(b):
    return tuple(i for i, y in enumerate(YS, 1) if abs(1 / (1 + b * b) + y * y / (b * b) - 1) < 1e-9)


def check(b):
    both = lambda P: math.dist(P, (1, 0)) + math.dist(P, (-1, 0))
    return tuple(i for i, y in enumerate(YS, 1) if abs(both((1, y)) - both((0, b))) < 1e-9)
