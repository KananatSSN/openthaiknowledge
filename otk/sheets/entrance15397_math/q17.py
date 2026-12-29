"""ข้อ 17 — f need not reach all of B, so g ∘ f may miss part of C.

``check`` lists small functions and compares domains, ranges and values."""
from itertools import product

PARAMS = {'onto': False}                        # f is onto B
ANSWER = '1'
VARIANTS = [{'onto': True}]


def solve(onto=False):
    return 'ไม่มี' if onto else '1'


def check(onto=False):
    B = range(3)
    one = all({g[y] for y in f} == {0, 1} for f in product(B, repeat=3) for g in product(range(2), repeat=3)
              if set(g) == {0, 1} and (not onto or set(f) == set(B)))
    X = [k / 4 for k in range(-40, 41)]
    two = [x for x in X if x >= 0] != [x for x in X if x * x >= 0]

    def p(x):
        return x * x - 4 * x + 3
    three = min(p(abs(x)) for x in X) != min(abs(p(x)) for x in X)

    def inverse(h, y):
        lo, hi = -50.0, 50.0
        for _ in range(100):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if h(m) < y else (lo, m)
        return lo

    def f(x):
        return (2 * x + 1) / 3

    def g(x):
        return x ** 3 - 3 * x * x + 3 * x
    four = abs(inverse(f, inverse(g, 1)) - inverse(g, inverse(f, 1))) < 1e-4
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if not v) or 'ไม่มี'
