"""ข้อ 29 — 1/2 + 1/4 + 1/8 + … = 1; the terms of the others do not go to 0.

``check`` compares partial sums."""
from math import cos, pi, sin

PARAMS = {'r': 0.5}                             # Σrⁿ in option 4
ANSWER = '4'
VARIANTS = [{'r': 2}]


def solve(r=0.5):
    return '4' if abs(r) < 1 else 'ไม่มี'


def check(r=0.5):
    F = (lambda n: cos(pi * n), lambda n: sin((2 * n - 1) * pi / 2), lambda n: (-1) ** n, lambda n: r ** n)
    ok = []
    for i, f in enumerate(F, 1):
        s = [sum(f(n) for n in range(1, m)) for m in (100, 101, 150, 201)]
        if max(s) - min(s) < 1e-9:
            ok.append(str(i))
    return ', '.join(ok) or 'ไม่มี'
