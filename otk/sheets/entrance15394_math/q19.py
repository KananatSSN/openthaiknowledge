"""ข้อ 19 — 2 sin 3x cos x = 0: kπ/3 for k = 0…5 add to 5π, and π/2 + 3π/2 = 2π.

``check`` tests multiples of π/6 and makes sure no sign change is missed."""
from math import pi, sin

PARAMS = {'m': 2}                               # 0 ≤ x < mπ
ANSWER = 7
VARIANTS = [{'m': 1}]


def solve(m=2):
    return sum(range(3 * m)) / 3 + sum(k + 0.5 for k in range(m))


def check(m=2):
    def f(x):
        return sin(4 * x) + sin(2 * x)
    r = [k for k in range(6 * m) if abs(f(k * pi / 6)) < 1e-9]
    v = [f((k + 0.5) * pi / 600) for k in range(-1, 600 * m - 1)]
    return sum(r) / 6 if sum(a * b < 0 for a, b in zip(v, v[1:])) == len(r) else None
