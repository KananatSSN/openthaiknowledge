"""ข้อ 21 — x₂ + x₃ = 28, so x₁ + x₄ = 32 and x₄ − x₁ = 8: 12 and 20. The new ends are 20 and 39: 19/59.

``check`` searches ordered data in halves and computes the coefficient of range of the new data."""
from fractions import Fraction

PARAMS = {'median': 14, 'mean': 15, 'spread': 8}
ANSWER = Fraction(19, 59)
VARIANTS = [{'mean': 14}, {'spread': 10}, {'median': 20, 'mean': 19, 'spread': 6}]


def solve(median, mean, spread):
    ends = 4 * mean - 2 * median
    return Fraction(2 * spread + 3, 2 * ends - 5)


def check(median, mean, spread):
    seen = set()
    for i in range(0, 81):
        x1 = Fraction(i, 2)
        x4 = x1 + spread
        for j in range(0, 41):
            x2 = x1 + Fraction(j, 2)
            x3 = 2 * median - x2
            data = [x1, x2, x3, x4]
            if data == sorted(data) and sum(data) == 4 * mean:
                new = [2 * x - 4 + k for k, x in enumerate(data)]
                seen.add((max(new) - min(new)) / (max(new) + min(new)))
    return seen.pop() if len(seen) == 1 else None
