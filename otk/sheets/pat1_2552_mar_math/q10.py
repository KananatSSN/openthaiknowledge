"""ข้อ 10 — R_g = (0, 1] lies in D_f: 1 is right. R_f = [−1, ∞) is not in D_g, f(−1) = f(1), and g is one-to-one.

The domains end at ``r`` for f and ``t`` for g. The answer lists the right choices. ``check`` samples the functions."""
from fractions import Fraction

PARAMS = {'r': 1, 't': 0}
ANSWER = (1,)
VARIANTS = [{'t': 1}, {'r': Fraction(1, 2)}, {'r': Fraction(1, 2), 't': -1}]


def solve(r, t):
    # on [0, r] f runs over [−1, r² − 1], on (−∞, −1] over [0, ∞)
    return tuple(i for i, v in enumerate((2 ** t <= r, False, r < 1, False), 1) if v)


def check(r, t):
    X = [Fraction(k, 8) for k in range(-80, 81)]
    in_f = lambda x: x <= -1 or 0 <= x <= r
    f = [x * x - 1 for x in X if in_f(x)]
    g = [2.0 ** float(x) for x in X if x <= t]
    right = (all(map(in_f, g)), all(y <= t for y in f), len(set(f)) == len(f), len(set(g)) < len(g))
    return tuple(i for i, v in enumerate(right, 1) if v)
