"""ข้อ 15 — ก x⁶ − 2x³ + 1 = (x³ − 1)² is never negative, so it is true; ข logₓ x⁴ = 4 and log base x² of 4 is −1 at x = 1/2.

``check`` scans x³ and solves for x numerically."""
from math import log

PARAMS = {'said': False, 'value': -1}
ANSWER = 'ข'
VARIANTS = [{'said': True}, {'value': 0}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(said=False, value=-1):
    # x² = 4^(1/value) has a solution other than 1 unless value is 0
    return _label(said, value != 0)


def check(said=False, value=-1):
    always = all((i / 100) ** 6 - 2 * (i / 100) ** 3 + 1 >= -1e-12 for i in range(-400, 401))
    xs = [k / 64 for k in range(1, 640) if k != 64]
    some = any(abs(log(log(x ** 4) / log(x)) / log(x * x) - value) < 1e-9 for x in xs)
    return _label(always == said, some)
