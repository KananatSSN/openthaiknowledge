"""ข้อ 2 — √(t²) = |t| for every real t; signs break the other four.

``check`` looks for counterexamples among small integers."""
from itertools import product

PARAMS = {'low': -3}                            # the numbers run from low to 3
ANSWER = 4
VARIANTS = [{'low': 1}]                         # for positive numbers all five hold


def solve(low=-3):
    if low > 0:
        return [1, 2, 3, 4, 5]
    return 4


def check(low=-3):
    ok = {1, 2, 3, 4, 5}
    for a, b, c, d in product(range(low, 4), repeat=4):
        t = (not (a < b and a and b) or 1 / a > 1 / b, not a < b or a * a < b * b, not (a < b and c < d) or a * c < b * d,
             ((a + b) ** 2) ** 0.5 == abs(a + b), abs(a + b) == abs(a) + abs(b))
        ok -= {i for i, v in enumerate(t, 1) if not v}
    return sorted(ok) if len(ok) > 1 else ok.pop()
