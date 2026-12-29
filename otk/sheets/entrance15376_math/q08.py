"""ข้อ 8 — the median and mode force x₂ = x₃ = 5; the sum of squares is least at the mean 5.5, which gives x₄ = 9.

``check`` tries every ordered set of whole numbers."""
from fractions import Fraction as F

PARAMS = {'x1': 3, 'mid': 5, 'mean': 5.5}
ANSWER = 0.5
VARIANTS = [{'mean': 6}, {'x1': 1, 'mean': 5}]


def solve(x1=3, mid=5, mean=5.5):
    x4 = 4 * mean - x1 - 2 * mid
    return (x4 - x1) / (x4 + x1)


def check(x1=3, mid=5, mean=5.5):
    for a in range(x1, 40):
        for b in range(a, 40):
            for c in range(b, 40):
                d = [x1, a, b, c]
                counts = {v: d.count(v) for v in d}
                mode = [v for v in counts if counts[v] == max(counts.values())]
                if a + b == 2 * mid and mode == [mid] and sum(d) == 4 * mean:
                    return F(c - x1, c + x1)
