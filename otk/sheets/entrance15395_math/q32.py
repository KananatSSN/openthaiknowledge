"""ข้อ 32 — x^(2(2n − k) − k) = xʳ gives k = (4n − r)/3 and 2n − k = (2n + r)/3.

``check`` multiplies the powers out for n = 1 to 4."""
from math import factorial

PARAMS = {'p': 2}                               # (xᵖ + 1/x)^(2n)
ANSWER = '1'
VARIANTS = [{'p': 1}]


def solve(p=2):
    return '1' if p == 2 else 'ไม่มี'


def check(p=2):
    def fact(a, b):
        return factorial(a // b) if a >= 0 and a % b == 0 else None

    def over(n, *f):
        if None in f:
            return None
        d = 1
        for x in f:
            d *= x
        return factorial(2 * n) / d
    opts = (lambda n, r: over(n, fact(2 * n + r, 3), fact(4 * n - r, 3)), lambda n, r: over(n, fact(4 * n - r, 3)),
            lambda n, r: over(n, fact(r, 1), fact(2 * n - r, 1)), lambda n, r: over(n, fact(2 * r, 1)))
    good = [True] * 4
    for n in range(1, 5):
        c = {0: 1}
        for _ in range(2 * n):
            d = {}
            for e, v in c.items():
                for s in (p, -1):
                    d[e + s] = d.get(e + s, 0) + v
            c = d
        for r, v in c.items():
            good = [g and o(n, r) == v for g, o in zip(good, opts)]
    return ', '.join(str(i) for i, g in enumerate(good, 1) if g) or 'ไม่มี'
