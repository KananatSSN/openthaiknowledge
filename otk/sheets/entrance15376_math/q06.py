"""ข้อ 6 — f(x) = ax⁴/4 + (3b/4)x^(4/3) + f(0); f(1) and f′(1) give a and b, and f is even.

``check`` adds f′ up from 0 to −1 with x = −u³, which makes the integrand a polynomial."""
from fractions import Fraction as F

PARAMS = {'f0': F(5, 4), 'f1': 3, 'd1': 5}
ANSWER = 3
VARIANTS = [{'f1': 4}, {'f0': 2, 'f1': 5}]


def solve(f0=F(5, 4), f1=3, d1=5):
    b = (4 * (f1 - f0) - d1) / 2
    a = d1 - b
    return a / 4 + 3 * b / 4 + f0


def check(f0=F(5, 4), f1=3, d1=5):
    b = next(F(i, 8) for i in range(-800, 801) if (d1 - F(i, 8)) / 4 + 3 * F(i, 8) / 4 == f1 - f0)
    a = d1 - b
    n, total = 60, 0

    def g(u):                           # f′(−u³)·(−3u²)
        return (a * (-u ** 3) ** 3 + b * -u) * -3 * u * u
    for i in range(n + 1):
        total += (1 if i in (0, n) else 4 if i % 2 else 2) * g(i / n)
    return round(float(f0 + total / (3 * n)), 4)
