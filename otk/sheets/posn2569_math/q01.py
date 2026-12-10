"""ข้อ 1 — Σ(xᵢ − 1)² = Σxᵢ² − 2Σxᵢ + n = 2569 − 4052 + 2569 = 1086.

The answer is Σ(xᵢ − c)² for n numbers with sum S1 and square sum S2. ``check`` builds an actual list with those sums."""

PARAMS = {'n': 2569, 'S1': 2026, 'S2': 2569, 'c': 1}
ANSWER = 1086
VARIANTS = [{'c': 2}, {'S1': 1500}, {'n': 100, 'S1': 50, 'S2': 300}]
TOL = 1e-9


def solve(n=2569, S1=2026, S2=2569, c=1):
    return S2 - 2 * c * S1 + n * c * c


def check(n=2569, S1=2026, S2=2569, c=1):
    import math
    m = S1 / n
    d = math.sqrt(S2 - S1 * S1 / n)
    xs = [m] * n
    xs[0] += d / math.sqrt(2)
    xs[1] -= d / math.sqrt(2)
    assert abs(sum(xs) - S1) < 1e-6 and abs(sum(x * x for x in xs) - S2) < 1e-6
    v = sum((x - c) ** 2 for x in xs)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
