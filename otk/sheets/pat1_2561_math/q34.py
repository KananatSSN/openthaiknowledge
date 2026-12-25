"""ข้อ 34 — with u = 2ˣ and v = log₅ y: uv = 2 + u² and 3uv = v² + 9 lead to 2u⁴ − 7u² − 4 = 0, so u = 2, v = 3,
x = 1, y = 125 and xy = 125 (the only pair).

The constants: 4 log₂₅ 5 = ``c`` and 9 = ``d``. The answer is the greatest xy with x > 0. ``check`` scans x for
solutions of the second equation after taking y from the first."""
import math

PARAMS = {'c': 2, 'd': 9}
ANSWER = 125
TOL = 1e-7
VARIANTS = [{'d': 5}, {'c': 3}, {'c': 1, 'd': 12}]


def solve(c, d):
    p = c - d                                            # 2w² + (3c − 2c − d)w − c² = 0, w = u²
    w = (-p + math.sqrt(p * p + 8 * c * c)) / 4
    if w <= 1:
        return None
    x = math.log2(w) / 2
    return x * 5 ** (math.sqrt(w) + c / math.sqrt(w))


def check(c, d):
    v = lambda x: (c + 4 ** x) / 2 ** x
    g = lambda x: 3 * 2 ** x * v(x) - v(x) ** 2 - d
    best = None
    xs = [0.0007 + i / 200 for i in range(1000)]
    for a, b in zip(xs, xs[1:]):
        if g(a) * g(b) < 0:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if g(m) * g(a) > 0 else (a, m)
            best = max(best or 0, a * 5 ** v(a))
    return best
