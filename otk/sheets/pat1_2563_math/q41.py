"""ข้อ 41 — f′(x) = −3(x + 3)(x + 5); the local maximum is f(−3) = 54 + c = 53, so c = −1 and f(−1) = 33.

``top`` is the maximum 53. ``check`` finds the peak of f − c by a scan and a ternary search."""
PARAMS = {'top': 53}
ANSWER = 33
TOL = 1e-7
VARIANTS = [{'top': 55}, {'top': 50}, {'top': 57}]


def solve(top):
    c = top - 54
    return -c ** 3 - 12 * c ** 2 - 45 * c + c


def check(top):
    g = lambda x: -x ** 3 - 12 * x * x - 45 * x
    xs = [-10 + i / 50 for i in range(1001)]
    [i] = [i for i in range(1, 1000) if g(xs[i]) > g(xs[i - 1]) and g(xs[i]) >= g(xs[i + 1])]
    lo, hi = xs[i - 1], xs[i + 1]
    for _ in range(100):
        p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (p, hi) if g(p) < g(q) else (lo, q)
    c = top - g(lo)
    return g(c) + c
