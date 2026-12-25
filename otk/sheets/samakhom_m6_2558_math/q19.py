"""ข้อ 19 — (x − 1)·log 3 + 2(x − 1)/(x + 2)·log 2 = 0: x = 1 or x + 2 = −2 log₃ 2.

``b`` is the 3, with 2b on the right. The answer lists the roots from the smallest. ``check`` finds them by bisection."""
import math

PARAMS = {'b': 3}
ANSWER = (-2 - 2 * math.log(2, 3), 1)
VARIANTS = [{'b': 2}, {'b': 5}, {'b': 7}]


def solve(b):
    return -2 - 2 * math.log(2) / math.log(b), 1


def check(b):
    g = lambda x: x * math.log(b) + x / (x + 2) * math.log(8) - math.log(2 * b)
    out = []
    for lo, hi in ((-40.0, -2.0001), (-1.9999, 40.0)):
        xs = [lo + (hi - lo) * k / 5000 for k in range(5001)]
        for p, q in zip(xs, xs[1:]):
            if g(p) * g(q) < 0:
                for _ in range(100):
                    m = (p + q) / 2
                    p, q = (m, q) if g(m) * g(p) > 0 else (p, m)
                out.append(p)
    return tuple(out)
