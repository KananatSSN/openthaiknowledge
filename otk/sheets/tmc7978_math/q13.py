"""ข้อ 13 — c³ = a³ + b³ + 3abc, so 6 + 3abc = 0 and abc = −2.

``check`` solves for b with a chosen a; k is the 6."""
PARAMS = {'k': 6}
ANSWER = -2
TOL = 1e-6
VARIANTS = [{'k': -9}]


def solve(k=6):
    return -k / 3


def check(k=6):
    values = []
    for a in (1.0, 2.0, -3.0):
        # a³ + b³ − (a + b)³ = −3ab(a + b) = k
        disc = 9 * a ** 4 - 12 * a * k
        if disc >= 0:
            b = (-3 * a * a + disc ** 0.5) / (6 * a)
            assert abs(a ** 3 + b ** 3 - k - (a + b) ** 3) < 1e-6
            values.append(a * b * (a + b))
    return sum(values) / len(values)

