"""ข้อ 38 — with s = sin θ: tan(A + B) = 1/(1 − s + s²) and tan 2C = 2√(s − s²)/(1 − s + s²), so s − s² = ¼, s = ½ and
3/16 + 9/16 = 0.75.

The 1 in B is ``k`` and the s in C is ks. s = k/2 is a double root, so ``check`` finds where A + B − 2C comes down to 0."""
import math

PARAMS = {'k': 1}
ANSWER = 0.75
TOL = 1e-6
VARIANTS = [{'k': 0.5}, {'k': 1.5}, {'k': 0.8}]


def solve(k):
    s2 = k * k / 4
    return 3 * s2 * s2 + (1 - s2) ** 2


def check(k):
    def gap(s):
        A = math.asin(s / math.sqrt(1 + s * s))
        return A + math.atan(k - s) - 2 * math.atan(math.sqrt(max(0.0, k * s - s * s)))
    top = min(1, k)
    xs = [top * j / 2000 for j in range(1, 2000)]
    j = min(range(len(xs)), key=lambda i: gap(xs[i]))
    lo, hi = xs[j - 1], xs[j + 1]
    for _ in range(60):
        p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, q) if gap(p) < gap(q) else (p, hi)
    s = (lo + hi) / 2
    assert abs(gap(s)) < 1e-9
    return 3 * s ** 4 + math.cos(math.asin(s)) ** 4
