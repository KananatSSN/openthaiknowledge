"""ข้อ 7 — r(t) = ⟨e^π, t⁵ ln t, tan(3t + 1)⟩: r′(t) = ⟨0, 5t⁴ ln t + t⁴, 3 sec²(3t + 1)⟩.

The answer is r′ at t = 0.5 and t = 2 (six numbers). ``check`` differences r numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 3.0}
TS = (0.5, 2.0)
VARIANTS = [{"k": 1.0}, {"k": 2.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=3.0):
    out = []
    for t in TS:
        out += [0.0, 5 * t ** 4 * math.log(t) + t ** 4, k / math.cos(k * t + 1) ** 2]
    return tuple(out)


def check(k=3.0):
    comps = (lambda t: math.exp(math.pi), lambda t: t ** 5 * math.log(t), lambda t: math.tan(k * t + 1))
    out = []
    for t in TS:
        out += [deriv(f, t, 1e-4) for f in comps]
    return tuple(out)


ANSWER = solve()
