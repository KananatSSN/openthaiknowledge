"""ข้อ 58 — (3^(x²) − 9)(3^(2x) − 3) = 0 gives x = ±√2 and ½.

``check`` finds the roots by sign changes in the printed equation."""
PARAMS = {'p': 2}                               # the first bracket is 3^(x²) − 3^p
ANSWER = 4.25
TOL = 1e-7
VARIANTS = [{'p': 3}, {'p': 1.5}]


def solve(p=2):
    return 2 * p + 0.25


def check(p=2):
    def f(x):
        return 3 ** (x * x + 2 * x) - 3 ** (x * x + 1) - 3 ** p * 9 ** x + 3 ** (p + 1)
    out, n = 0, 997
    for i in range(-3 * n, 3 * n):
        lo, hi = i / n + 0.0002, (i + 1) / n + 0.0002
        if f(lo) * f(hi) < 0:
            up = f(hi) > 0
            for _ in range(100):
                m = (lo + hi) / 2
                if (f(m) > 0) == up:
                    hi = m
                else:
                    lo = m
            out += lo * lo
    return out
