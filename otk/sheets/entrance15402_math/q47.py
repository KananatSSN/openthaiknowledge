"""ข้อ 47 — ŷ = 10.8 + 1.7(x − 3), and x = 3.5 gives 11.65.

``check`` uses the normal equations."""
from fractions import Fraction as F

PARAMS = {'x': F(7, 2)}
ANSWER = 11.65
VARIANTS = [{'x': F(6)}]
_Y = (8, 9, 10, 12, 15)


def solve(x=F(7, 2)):
    m = F(sum(t * y for t, y in zip(range(-2, 3), _Y)), 10)
    return F(sum(_Y), 5) + m * (x - 3)


def check(x=F(7, 2)):
    X = range(1, 6)
    n, p, q, r, s = 5, sum(X), sum(_Y), sum(t * t for t in X), sum(t * y for t, y in zip(X, _Y))
    m = F(n * s - p * q, n * r - p * p)
    return (q - m * p) / n + m * x
