"""ข้อ 14 — sin 3θ/sin θ = 2cos 2θ + 1 and cos 3θ/cos θ = 2cos 2θ − 1, so the left side is 8cos 2θ = 1;
cos 2θ = 1/8 gives cos²θ = 9/16 and cos θ = 3/4.

The answer is cos θ for θ in (0, π/2). ``check`` bisects on θ in the original equation."""

import math

PARAMS = {'rhs': 1}
ANSWER = 0.75
VARIANTS = [{'rhs': 2}, {'rhs': -4}, {'rhs': 4}]


def solve(rhs=1):
    return math.sqrt((1 + rhs / 8) / 2)


def check(rhs=1):
    lhs = lambda t: (math.sin(3 * t) / math.sin(t)) ** 2 - (math.cos(3 * t) / math.cos(t)) ** 2
    lo, hi = 1e-9, math.pi / 2 - 1e-9          # lhs falls from 8 to −8 across the interval
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if lhs(mid) > rhs else (lo, mid)
    return math.cos(lo)
