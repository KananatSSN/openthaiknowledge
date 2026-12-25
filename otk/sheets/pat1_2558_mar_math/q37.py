"""ข้อ 37 — with w = 2^(4x) and L = log_½ y: 2^(2x)·L = 2 + w and 3(2 + w) = 9 + L², so 2w² − 7w − 4 = 0, w = 4. Then x = ½, y = ⅛
and x/y = 4.

The constant 9 on the right is ``c``. ``check`` scans x, taking y from the first printed equation."""
import math

PARAMS = {'c': 9}
ANSWER = 4
TOL = 1e-6
VARIANTS = [{'c': 16}, {'c': 6}, {'c': 12}]


def solve(c):
    w = (c - 2 + math.sqrt((c - 2) ** 2 + 32)) / 4
    return math.log2(w) / 4 * 2 ** ((2 + w) / math.sqrt(w))


def check(c):
    y_of = lambda x: 0.25 ** ((1 + 2 ** (4 * x - 1)) / 2 ** (2 * x))
    g = lambda x: 9 * 4 ** x * math.log(y_of(x), 1 / 8) - c - math.log(y_of(x), 0.5) ** 2
    xs = [-2 + k / 100 + 0.0003 for k in range(400)]
    out = []
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            out.append(a / y_of(a))
    return min(out) if out else None
