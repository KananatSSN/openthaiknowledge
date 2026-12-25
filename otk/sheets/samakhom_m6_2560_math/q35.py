"""ข้อ 35 — tan 20°, tan 80° and −tan 40° = tan 140° are the roots of t³ − 3√3t² − 3t + √3; its slope is 0 at √3 ± 2.

``deg`` is the 20, with deg + 60 for 80 and 60 − deg for 40. The answer lists the roots from the smallest. ``check`` uses bisection."""
import math

PARAMS = {'deg': 20}
ANSWER = (math.sqrt(3) - 2, math.sqrt(3) + 2)
VARIANTS = [{'deg': 10}, {'deg': 25}, {'deg': 5}]


def solve(deg):
    t = math.tan(math.radians(3 * deg))
    return t - math.sqrt(t * t + 1), t + math.sqrt(t * t + 1)


def check(deg):
    T = sorted((math.tan(math.radians(deg)), -math.tan(math.radians(60 - deg)), math.tan(math.radians(deg + 60))))
    out = []
    for lo, hi in zip(T, T[1:]):
        for _ in range(100):
            x = (lo + hi) / 2                             # the sum goes down from +∞ to −∞ between two poles
            lo, hi = (x, hi) if sum(1 / (x - t) for t in T) > 0 else (lo, x)
        out.append(lo)
    return tuple(out)
