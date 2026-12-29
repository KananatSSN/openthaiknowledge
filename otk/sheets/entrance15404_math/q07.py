"""ข้อ 7 — The arcsine runs from −π/2 to π/2 only.

``check`` compares the options, for several n, with the least and the greatest value."""
from math import acos, asin, pi

PARAMS = {'f': 'arcsin'}
ANSWER = '5'
VARIANTS = [{'f': 'arccos'}]


def solve(f='arcsin'):
    return '5' if f == 'arcsin' else '2'


def check(f='arcsin'):
    g = asin if f == 'arcsin' else acos
    v = [g(k / 100) for k in range(-100, 101)]
    ends = (min(v), max(v))
    N = range(-2, 3)
    opts = ([(0, pi / 2)], [(0, pi)], [((2 * n - 1) * pi / 2, (2 * n + 1) * pi / 2) for n in N], [(n * pi, 3 * n * pi / 2) for n in N])
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if all(abs(a - ends[0]) + abs(b - ends[1]) < 1e-9 for a, b in o)) or '5'
