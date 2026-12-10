"""ข้อ 25 — 2cos θ − sec θ = cos 2θ/cos θ, so the product telescopes to cos 192°/cos 12° = −1.

The answer is the product. ``check`` multiplies in floats."""

PARAMS = {'start': 12, 'n': 4}
ANSWER = -1
VARIANTS = [{'start': 20, 'n': 3}, {'start': 30, 'n': 2}, {'start': 15, 'n': 5}]
TOL = 1e-6


def solve(start=12, n=4):
    import math
    v = math.cos(math.radians(start * 2 ** n)) / math.cos(math.radians(start))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(start=12, n=4):
    import math
    v = 1.0
    for i in range(n):
        t = math.radians(start * 2 ** i)
        v *= 2 * math.cos(t) - 1 / math.cos(t)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
