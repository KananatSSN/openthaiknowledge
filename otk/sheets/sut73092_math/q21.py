"""ข้อ 21 — ปริมาตร = c³/(6pq) = 216/108 = 2. ``check`` integrates c − px − qy over R with Gauss–Legendre."""

from otk.sheets._shared.calculus import gauss2

PARAMS = {"p": 6.0, "q": 3.0, "c": 6.0}
ANSWER = 2.0
VARIANTS = [{"p": 2.0}, {"q": 1.0}, {"c": 12.0}]


def solve(p=6.0, q=3.0, c=6.0):
    return c ** 3 / (6 * p * q)


def check(p=6.0, q=3.0, c=6.0):
    return gauss2(lambda x, y: c - p * x - q * y, 0.0, c / p, lambda x: 0.0, lambda x: (c - p * x) / q, n=8)
