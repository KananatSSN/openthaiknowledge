"""ข้อ 45 — with the lower end taken as 0, (1 − 2n)aₙ = 2^(1 − 2n), and the sum is (1/2)/(1 − 1/4).

As printed the integral from 0 has no value; this is the reading of the key. ``check`` gets
2^(1 − 2n) as (2n − 1) times the integral of x^(−2n) from 2 on, with u = 1/x."""
from fractions import Fraction as F

PARAMS = {'top': 2}
ANSWER = F(2, 3)
TOL = 1e-6
VARIANTS = [{'top': 3}, {'top': 4}]


def solve(top=2):
    return F(1, top) / (1 - F(1, top ** 2))


def check(top=2):
    total, m = 0.0, 200
    h = 1 / top / m
    for n in range(1, 25):
        p = 2 * n - 2
        area = sum(h / 6 * ((i * h) ** p + 4 * ((i + 0.5) * h) ** p + ((i + 1) * h) ** p) for i in range(m))
        total += (2 * n - 1) * area
    return total
