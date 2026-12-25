"""ข้อ 24 — a is the mean, 64⅙, and b the median of the middle marks, 69.5: a − b = −16/3.

``f`` holds the numbers of students. ``check`` finds both least values by narrowing."""
from fractions import Fraction

PARAMS = {'f': (3, 8, 13, 6)}
ANSWER = Fraction(-16, 3)
TOL = 1e-4
VARIANTS = [{'f': (9, 2, 3, 1)}, {'f': (1, 4, 3, 13)}, {'f': (5, 5, 5, 6)}]
X = (Fraction(59, 2), Fraction(99, 2), Fraction(139, 2), Fraction(179, 2))


def solve(f):
    data = sorted(x for x, k in zip(X, f) for _ in range(k))
    return sum(data) / len(data) - data[len(data) // 2]


def check(f):
    def least(g):
        lo, hi = 0.0, 120.0
        for _ in range(100):
            a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            lo, hi = (a, hi) if g(a) > g(b) else (lo, b)
        return lo
    return (least(lambda t: sum(k * (float(x) - t) ** 2 for x, k in zip(X, f)))
            - least(lambda t: sum(k * abs(float(x) - t) for x, k in zip(X, f))))
