"""ข้อ 24 — sin(−θ) = −sin θ. It falls in the third quadrant, sin(3π/2) is not 0, and the amplitude is 1.

``check`` tests the statements on angles."""
from math import pi, sin

PARAMS = {'s': -1}                              # f(θ) = s·f(−θ)
ANSWER = '2'
VARIANTS = [{'s': 1}]


def solve(s=-1):
    return '2' if s == -1 else '5'


def check(s=-1):
    q = [sin(pi + k * pi / 100) for k in range(51)]
    T = [k * pi / 24 for k in range(-48, 49)]
    t = (all(a < b for a, b in zip(q, q[1:])), all(abs(sin(x) - s * sin(-x)) < 1e-9 for x in T),
         all(abs(sin((k / 2 + 1) * pi)) < 1e-9 for k in range(-4, 5)), abs(max(sin(x) for x in T) - 2) < 1e-9)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or '5'
