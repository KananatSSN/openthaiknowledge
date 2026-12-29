"""ข้อ 31 — 1 − eˣ ≥ 0 gives D_g = (−∞, 0] and R_g = {1}: 1 is not in D_g, so D_g ⊂ R_g′.

The printed key says option 4, but D_g ∩ [1, ∞) is empty. ``check`` samples g and tests the four statements."""
from math import exp

PARAMS = {'c': 1}                               # f(c − eˣ)
ANSWER = '1'
VARIANTS = [{'c': 4}]


def solve(c=1):
    # c = 4: D_g reaches ln 4 = 1.386, so it takes in 1 and R_g ⊂ D_g ∩ [1, ∞)
    return '1' if c < exp(1) else '4'


def check(c=1):
    xs = [k / 8 for k in range(-80, 81)]
    g = {x: 1 for x in xs if c - exp(x) >= 0}
    D, R, up = set(g), set(g.values()), {x for x in xs if x >= 1}
    truth = (not D & R, {x for x in xs if x not in D} <= R, D <= R | up, R <= D & up)
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if t)
