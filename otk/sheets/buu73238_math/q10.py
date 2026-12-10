"""ข้อ 10 — a(t) = ⟨2t, 3, 4t³⟩, v(0) = ⟨0, 1, −1⟩: v(t) = ⟨t², 3t + 1, t⁴ − 1⟩, v(2) = ⟨4, 7, 15⟩.

The answer is v(T) (T = 2). ``check`` integrates a by Gauss quadrature.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"T": 2.0}
ANSWER = (4.0, 7.0, 15.0)
VARIANTS = [{"T": 1.0}, {"T": 0.0}, {"T": 3.0}]
TOL = 1e-9


def solve(T=2.0):
    return (T * T, 3 * T + 1, T ** 4 - 1)


def check(T=2.0):
    v0 = (0.0, 1.0, -1.0)
    acc = (lambda t: 2 * t, lambda t: 3.0, lambda t: 4 * t ** 3)
    return tuple(v + gauss(a, 0.0, T) for v, a in zip(v0, acc))
