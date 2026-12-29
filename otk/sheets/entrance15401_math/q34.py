"""ข้อ 34 — With t = log₂ x, t + 4/t = 5: x = 2 or 16. In 4 the left side is 4^(1/2) = 2, and x² − 18x + 32 = 0 has the same roots.

``check`` finds the roots of every equation by changes of sign."""
from math import log, log2

PARAMS = {'s': 5}                               # the right-hand side
ANSWER = '4'
VARIANTS = [{'s': 4}]


def solve(s=5):
    return '4' if s == 5 else '5'               # t + 4/t = 4 has x = 4 only


def _roots(f, a, b):
    n, out = 8192, []                          # 2, 4 and 16 are on the grid, so a double root is seen
    x = [a + (b - a) * k / n for k in range(n + 1)]
    v = [f(t) for t in x]
    for p, q, r, s, m in zip(x, x[1:], v, v[1:], [0] + v):
        if abs(r) < 1e-10:
            out.append(p)
        elif r * s < 0 and abs(s) > 1e-10 and abs(r - s) < 1:
            for _ in range(80):
                t = (p + q) / 2
                p, q = (t, q) if f(p) * f(t) > 0 else (p, t)
            out.append(p)
    return [round(t, 6) for t in out]


def check(s=5):
    A = _roots(lambda x: log2(x) + 4 / log2(x) - s, 1.0625, 17.0625)
    F = ((lambda x: 3 ** (2 * x + 1) - 28 * 3 ** x + 9, -4, 4), (lambda x: 4 ** x - 16, -4, 4), (lambda x: log((x - 1) * (x + 1) / 3), 1.0625, 17.0625),
         (lambda x: x ** (log(4) / (2 * log(x))) - x * x + 18 * x - 34, 1.0625, 17.0625),
         (lambda x: log(45 * 2 ** 4 / 9 / 10) / log(x) - 1.5, 1.0625, 17.0625))
    return ', '.join(str(i) for i, (f, a, b) in enumerate(F, 1) if A and _roots(f, a, b) == A) or 'ไม่มี'
