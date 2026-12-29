"""ข้อ 48 — With 2522 as 0: ŷ = 3.8 + 1.5t, and t = 5 gives 11.3 thousand.

``check`` uses the normal equations with 2520 as 1."""
from fractions import Fraction as F

PARAMS = {'year': 2527}
ANSWER = 11300
VARIANTS = [{'year': 2528}]
_Y = (1, 2, 4, 5, 7)


def solve(year=2527):
    m = F(sum(t * y for t, y in zip(range(-2, 3), _Y)), 10)
    return 1000 * (F(sum(_Y), 5) + m * (year - 2522))


def check(year=2527):
    X = range(1, 6)
    n, p, q, r, s = 5, sum(X), sum(_Y), sum(x * x for x in X), sum(x * y for x, y in zip(X, _Y))
    m = F(n * s - p * q, n * r - p * p)
    return 1000 * ((q - m * p) / n + m * (year - 2519))
