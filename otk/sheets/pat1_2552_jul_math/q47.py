"""ข้อ 47 — the terms alternate between two numbers p and q with p + q = pq, and 50(p + q) = 250: they are (5 ± √5)/2, each √5/2 from 2.5.

250 is ``total``; in general 2.5 is total/100. ``check`` finds the first term by bisection and runs the rule."""
import math

PARAMS = {'total': 250}
ANSWER = math.sqrt(5) / 2
TOL = 1e-6
VARIANTS = [{'total': 300}, {'total': 400}, {'total': 450}]


def solve(total):
    s = total / 50
    return math.sqrt(s * s - 4 * s) / 2


def check(total):
    def run(a, n):
        out = [a]
        while len(out) < n:
            out.append(1 / (1 - 1 / out[-1]))
        return out
    lo, hi = 2.0, 100.0
    for _ in range(60):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if sum(run(a, 100)) < total else (lo, a)
    return abs(run(lo, 2552)[-1] - total / 100)
