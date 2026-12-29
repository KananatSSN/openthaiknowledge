"""ข้อ 14 — The centres are 2a and 2b from the corner (sin 30° = ½) and a + b apart: 2b − 2a = a + b, b = 3a.

``solve`` returns b for a = 1; ``check`` bisects the distance equation."""

PARAMS = {'s': 0.5}                             # sine of half the angle
ANSWER = 2                                      # 1 : 3
VARIANTS = [{'s': 1 / 3}]                       # 1 : 2
OPTIONS = (2, 3, 1.5, 5 / 3, 9 / 4)


def solve(s=0.5):
    b = (1 + s) / (1 - s)
    return next(i for i, v in enumerate(OPTIONS, 1) if abs(v - b) < 1e-6)


def check(s=0.5):
    lo, hi = 1.0, 100.0
    for _ in range(100):
        b = (lo + hi) / 2
        lo, hi = (b, hi) if b / s - 1 / s < b + 1 else (lo, b)
    return next(i for i, v in enumerate(OPTIONS, 1) if abs(v - lo) < 1e-6)
