"""ข้อ 15 — ปริมาตร = b(ca − a²/2)/2 = 2(12 − 4.5)/2 = 7.5 (ข้อ 14's solid). ``check``: Gauss–Legendre."""

from otk.sheets._shared.calculus import gauss2

PARAMS = {"a": 3.0, "b": 2.0, "c": 4.0}
ANSWER = 7.5
VARIANTS = [{"c": 6.0}, {"a": 2.0}, {"b": 1.0, "c": 5.0}]


def solve(a=3.0, b=2.0, c=4.0):
    return b * (c * a - a * a / 2) / 2


def check(a=3.0, b=2.0, c=4.0):
    return gauss2(lambda x, y: (c - x) / 2, 0.0, a, lambda x: 0.0, lambda x: b, n=8)
