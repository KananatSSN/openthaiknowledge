"""ข้อ 18 — in powers of 2 the equation is 2^x + 2·8^x + 4·4^x = 4 + 3·8^x; with t = 2^x, t³ − 4t² − t + 4 = (t − 4)(t² − 1) = 0, so
t = 4 or 1, x = 2 or 0, and m = 2 (in 1.5 < m ≤ 2.5).

The answer is m. ``solve`` factors the cubic; ``check`` scans x for sign changes of the exponent difference."""

PARAMS = {'rhs': 4}
ANSWER = 2.0
VARIANTS = [{'rhs': 9}, {'rhs': 3}, {'rhs': 1}]
TOL = 1e-6


def solve(rhs=4):
    import numpy as np
    # t³ − 4t² − t + rhs·… : 2^x + 4·4^x + 2·8^x = rhs + 3·8^x  ->  t³ − 4t² − t + rhs = 0
    ts = [r.real for r in np.roots([1, -4, -1, rhs]) if abs(r.imag) < 1e-9 and r.real > 0]
    import math
    return max(math.log2(t) for t in ts)


def check(rhs=4):
    f = lambda x: 2 ** x + 2 * 8 ** x + 4 * 4 ** x - rhs - 3 * 8 ** x
    xs = [-10.0003 + i * 0.001 for i in range(16001)]
    best = None
    for a, b in zip(xs, xs[1:]):
        if f(a) == 0 or (f(a) > 0) != (f(b) > 0):
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if (f(m) > 0) == (f(a) > 0) else (a, m)
            best = a
    return best
