"""ข้อ 3 — p is true, q ∧ r is false and s ∨ t is true. (q ∧ s) → (p ∧ q) is then always true; the others can be false:
choice 1.

``also`` holds extra facts (proposition, truth value). The answer lists the choices that must be true. ``check`` uses
arithmetic modulo 2."""
from itertools import product

PARAMS = {'also': ()}
ANSWER = (1,)
VARIANTS = [{'also': (('q', False),)}, {'also': (('s', True),)}, {'also': (('r', True), ('s', True))}]


def solve(also):
    imp = lambda a, b: (not a) or b
    good = [True] * 4
    for p, q, r, s, t in product((True, False), repeat=5):
        if imp(p, q and r) or p != (s or t) or any({'q': q, 'r': r, 's': s, 't': t}[n] != v for n, v in also):
            continue
        facts = (imp(q and s, p and q), imp(s and t, not q), (q or s) == p, imp(imp(p, r), s))
        good = [g and bool(f) for g, f in zip(good, facts)]
    return tuple(i for i, g in enumerate(good, 1) if g)


def check(also):
    # p = 1 here, so each choice is written with p = 1 and tested by counting the rows where it is 0
    zeros = [0] * 4
    for q, r, s, t in product((0, 1), repeat=4):
        allowed = (1 - q * r) * (s + t - s * t)
        for n, v in also:
            bit = {'q': q, 'r': r, 's': s, 't': t}[n]
            allowed *= bit if v else 1 - bit
        values = (1 - q * s * (1 - q), 1 - s * t * q, q + s - q * s, 1 - r * (1 - s))
        for i, v in enumerate(values):
            zeros[i] += allowed * (1 - v)
    return tuple(i for i, z in enumerate(zeros, 1) if z == 0)
