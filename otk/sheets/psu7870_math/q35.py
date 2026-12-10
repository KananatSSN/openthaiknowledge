"""ข้อ 35 — with u = 3^(2x), v = 3^y: u³ + v³ = 3140 and uv = 3⁴ = 81, so s = u + v solves s³ − 243s − 3140 = 0: s = 20.

The answer is u + v. ``k`` is 2x + y. ``solve`` takes the cubic's root; ``check`` finds x numerically."""

PARAMS = {'total': 3140, 'k': 4}
ANSWER = 20.0
VARIANTS = [{'total': 19710}, {'total': 9550}, {'k': 2, 'total': 730}]
TOL = 1e-6


def solve(total=3140, k=4):
    import numpy as np
    P = 3.0 ** k
    roots = [r.real for r in np.roots([1, 0, -3 * P, -total]) if abs(r.imag) < 1e-9 and r.real >= 2 * P ** 0.5 - 1e-9]
    return max(roots)


def check(total=3140, k=4):
    f = lambda x: 729.0 ** x + 27.0 ** (k - 2 * x) - total
    xs = [-5.00037 + i * 0.001 for i in range(10001)]
    out = set()
    for lo, hi in zip(xs, xs[1:]):
        if (f(lo) > 0) != (f(hi) > 0):
            for _ in range(80):
                m = (lo + hi) / 2
                lo, hi = (m, hi) if (f(m) > 0) == (f(lo) > 0) else (lo, m)
            out.add(round(9.0 ** lo + 3.0 ** (k - 2 * lo), 6))
    return out.pop() if len(out) == 1 else None
