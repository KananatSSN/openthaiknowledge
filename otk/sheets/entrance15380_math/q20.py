"""ข้อ 20 — f rises to 1 at π/2 and cosec goes on rising from 1; g falls to 0, then jumps down and rises.

``check`` compares values in fine steps."""
from math import cos, pi, sin, tan

PARAMS = {'right': 'tan'}
ANSWER = '1'
VARIANTS = [{'right': 'cos'}]                   # g = cos x throughout: it falls, so option 2 holds as well


def solve(right='tan'):
    return '1' if right == 'tan' else '1, 2'


def check(right='tan'):
    xs = [pi * k / 1000 for k in range(1, 1000)]
    f = [sin(x) if x <= pi / 2 else 1 / sin(x) for x in xs]
    g = [cos(x) if x <= pi / 2 or right == 'cos' else tan(x) for x in xs]

    def up(v):
        return all(p < q for p, q in zip(v, v[1:]))

    def down(v):
        return all(p > q for p, q in zip(v, v[1:]))
    truth = (up(f) and not up(g), down(g) and not down(f), up(f) and up(g), down(f) and down(g))
    return ', '.join(str(i) for i, v in enumerate(truth, 1) if v)
