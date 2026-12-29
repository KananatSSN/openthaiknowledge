"""ข้อ 20 — The chord facing the angle θ in a unit circle has PQ² = 1 + 1 − 2 cos θ.

``check`` places P and Q and compares the options."""
from math import cos, dist, pi, sin, sqrt

PARAMS = {'rest': False}                        # θ is the arc PQ, or what is left of a half turn
ANSWER = '1'
VARIANTS = [{'rest': True}]


def solve(rest=False):
    return '2' if rest else '1'


def check(rest=False):
    opts = (lambda t: 2 - 2 * cos(t), lambda t: 2 + 2 * cos(t), lambda t: 2 - 2 * sin(t), lambda t: 2 + 2 * sin(t))
    T = ((2.0, 3.9), (1.7, 4.5), (3.0, 3.5))    # directions of P and Q
    ok = []
    for i, o in enumerate(opts, 1):
        if all(abs(sqrt(o(pi - (q - p) if rest else q - p)) - dist((cos(p), sin(p)), (cos(q), sin(q)))) < 1e-9 for p, q in T):
            ok.append(str(i))
    return ', '.join(ok)
