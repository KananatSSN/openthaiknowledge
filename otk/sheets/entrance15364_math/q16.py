"""ข้อ 16 — f⁻¹(x) = x² and g⁻¹ both rise, and so do g and f; the jump of g at 1 is upwards.

``check`` samples both compositions."""
from math import sqrt

PARAMS = {'jump': 1}
ANSWER = 'ก, ข'
VARIANTS = [{'jump': -3}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(jump=1):
    return _label(jump >= 0, jump >= 0)


def check(jump=1):
    def g(x):
        return x if x < 1 else x + jump
    ts = [k / 50 for k in range(0, 300)]
    first = [g(t * t) for t in ts]
    second = sorted((g(t), sqrt(t)) for t in ts)
    return _label(all(p < q for p, q in zip(first, first[1:])), all(p[1] < q[1] for p, q in zip(second, second[1:])))
