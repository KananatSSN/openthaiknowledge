"""ข้อ 15 — y = f(log x) with y > 0 forces log x ≥ 0: D_g = [1, ∞) and R_g = {1}, so D_g ∪ R_g = [1, ∞) (option 4).

The answer is the union as intervals (lo, hi), hi None for ∞. ``t`` is where f switches (0). ``solve`` reads it off; ``check`` samples
x on a log grid."""

import math

PARAMS = {'t': 0}
ANSWER = ((1, None),)
VARIANTS = [{'t': -1}, {'t': -2}, {'t': 1}]


def solve(t=0):
    d = 10 ** t
    if d <= 1:
        return ((d, None),)
    return ((1, 1), (d, None))


def check(t=0):
    xs = [10 ** (k / 100) for k in range(-500, 501)]
    dom = [x for x in xs if math.log10(x) >= t - 1e-12]
    d = min(dom)
    d = round(d, 9)
    d = int(d) if d == int(d) else d
    return ((d, None),) if d <= 1 else ((1, 1), (d, None))
