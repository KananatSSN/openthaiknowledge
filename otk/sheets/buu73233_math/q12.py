"""ข้อ 12 — a(t) = ⟨3t − 2, 2t, 1 − 6t²⟩, v(0) = ⟨1, 0, −1⟩: v(t) = ⟨3t²/2 − 2t + 1, t², t − 2t³ − 1⟩.

The answer is v at t = 1, 2 (six numbers). ``check`` integrates a(t) by Gauss quadrature from 0.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"v0": (1.0, 0.0, -1.0)}
TS = (1.0, 2.0)
VARIANTS = [{"v0": (0.0, 0.0, 0.0)}, {"v0": (2.0, -1.0, 3.0)}, {"v0": (-1.0, 5.0, 0.0)}]
TOL = 1e-9


def solve(v0=(1.0, 0.0, -1.0)):
    out = []
    for t in TS:
        out += [1.5 * t * t - 2 * t + v0[0], t * t + v0[1], t - 2 * t ** 3 + v0[2]]
    return tuple(out)


def check(v0=(1.0, 0.0, -1.0)):
    acc = (lambda t: 3 * t - 2, lambda t: 2 * t, lambda t: 1 - 6 * t * t)
    out = []
    for t in TS:
        out += [v + gauss(a, 0.0, t) for v, a in zip(v0, acc)]
    return tuple(out)


ANSWER = solve()
