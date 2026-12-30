"""ข้อ 105 — Differentiating gives (2/15)(105/2)x²√(x − 1) = 7x²√(x − 1).

``check`` compares a difference quotient with x²√(x − 1); m is the numerator 2 of 2/15."""
from math import sqrt

PARAMS = {'m': 2}
ANSWER = '7x²√(x − 1)'
VARIANTS = [{'m': 4}]


def solve(m=2):
    return f'{7 * m // 2}x²√(x − 1)'


def check(m=2):
    def F(x):
        return m / 15 * (15 * x * x + 12 * x + 8) * sqrt(x - 1) ** 3
    h, ks = 1e-5, set()
    for x in (1.5, 2.0, 3.7, 8.0):
        k = (F(x + h) - F(x - h)) / (2 * h) / (x * x * sqrt(x - 1))
        assert abs(k - round(k)) < 1e-5
        ks.add(round(k))
    assert len(ks) == 1
    return f'{ks.pop()}x²√(x − 1)'
