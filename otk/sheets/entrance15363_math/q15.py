"""ข้อ 15 — ก undoing −(x − 1)² with x ≤ 1 gives 1 − √(−x); ข f⁻¹(−1/4) = 1/2 and g⁻¹(1/2) = 1 − 1/4.

``check`` puts numbers through f and g."""
from math import sqrt

PARAMS = {'at': -0.25, 'said': 0.75}
ANSWER = 'ก, ข'
VARIANTS = [{'said': 0.5}, {'at': -1}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(at=-0.25, said=0.75):
    return _label(True, 1 - (1 - sqrt(-at)) ** 2 == said)


def check(at=-0.25, said=0.75):
    def f(x):
        return -(x - 1) ** 2
    first = all(abs(f(1 - sqrt(abs(y))) - y) < 1e-9 and 1 - sqrt(abs(y)) <= 1 for y in (0, -0.3, -2, -9, -50))
    # x with f(g(x)) = at, where g(x) = √(1 − x) must itself be at most 1
    xs = [i / 1000 for i in range(-3000, 1001)]
    hits = [x for x in xs if abs(f(sqrt(1 - x)) - at) < 1e-9 and sqrt(1 - x) <= 1]
    return _label(first, hits == [said])
