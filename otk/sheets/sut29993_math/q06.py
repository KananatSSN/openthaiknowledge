"""ข้อ 6 — f และ g มีลิมิตที่ 0 แต่ f/g ไม่มี.

Option 1 (1/x, 1): f has no limit. Option 2 (tan x, x² − 1): f/g → 0. Option 3 (3x, sin x): f/g → 3.
Option 4 (1 − x, x): limits 1 and 0, f/g blows up — the answer. ``solve`` uses each pair's limits and the
quotient rule (a limit of f/g exists when lim g ≠ 0, and fails when lim f ≠ 0 = lim g); ``check`` evaluates
at ±small x. The answer is the tuple of qualifying options.
"""

import math

PARAMS = {"options": (1, 2, 3, 4)}
ANSWER = (4,)
VARIANTS = [{"options": (1, 2, 3)}, {"options": (2, 4)}, {"options": (3, 4, 5)}]
PAIRS = {1: (lambda x: 1 / x, lambda x: 1.0), 2: (math.tan, lambda x: x * x - 1),
         3: (lambda x: 3 * x, math.sin), 4: (lambda x: 1 - x, lambda x: x), 5: (lambda x: x * x, math.sin)}
# (lim f or None, lim g, lim f/g when both are 0 — from the leading terms)
LIMITS = {1: (None, 1.0, None), 2: (0.0, -1.0, None), 3: (0.0, 0.0, 3.0), 4: (1.0, 0.0, None), 5: (0.0, 0.0, 0.0)}


def solve(options=(1, 2, 3, 4)):
    out = []
    for o in options:
        lf, lg, ratio = LIMITS[o]
        if lf is None:
            continue
        quotient_exists = lg != 0 or (lf == 0 and ratio is not None)
        if not quotient_exists:
            out.append(o)
    return tuple(out)


def _limit(fn):
    vals = [fn(x) for x in (1e-6, -1e-6, 1e-8, -1e-8)]
    return max(vals) - min(vals) < 1e-4 and all(abs(v) < 1e6 for v in vals)


def check(options=(1, 2, 3, 4)):
    return tuple(o for o in options if _limit(PAIRS[o][0]) and _limit(PAIRS[o][1])
                 and not _limit(lambda x, o=o: PAIRS[o][0](x) / PAIRS[o][1](x)))
