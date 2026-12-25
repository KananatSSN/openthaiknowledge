"""ข้อ 42 — (f − 1)² = (x³ + x − 1)² and f(0) = 0 give f = x³ + x. f′(g′(1)) = f′(0) = 1 and g′(f′(0)) = g′(1) = 0: 1.

``p`` and ``q`` are the 1 and 0. ``check`` gets f from the printed equation and takes derivatives numerically."""
import math

PARAMS = {'p': 1, 'q': 0}
ANSWER = 1
TOL = 1e-5
VARIANTS = [{'p': 2}, {'q': 1}, {'p': 0, 'q': -1}]


def solve(p, q):
    df, dg = (lambda x: 3 * x * x + 1), (lambda x: 2 * x - 2)
    return df(dg(p)) + dg(df(q))


def check(p, q):
    g = lambda x: x * x - 2 * x + 5

    def f(x):
        right = x ** 6 + 2 * x ** 4 - 2 * x ** 3 + x * x - 2 * x + 5
        root = math.sqrt(max(0, right - 4))               # it is 0 only near x = 0.682, where f − 1 changes sign
        return 1 - root if x < 0.6823278 else 1 + root
    slope = lambda h, x: (h(x + 1e-4) - h(x - 1e-4)) / 2e-4
    return slope(f, slope(g, p)) + slope(g, slope(f, q))
