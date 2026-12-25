"""ข้อ 39 — the range of f is (−∞, 5]. g(6) = 1 and f(1) = 4; f(3) = −4 and g(−4) = f(−3) = −4; the difference is 8.

f(x) = c − x²; the inputs are u and v. ``check`` decides membership of the range by looking for a preimage."""
PARAMS = {'c': 5, 'u': 6, 'v': 3}
ANSWER = 8
VARIANTS = [{'u': 4}, {'c': 2, 'v': 1}, {'c': 10, 'u': 11, 'v': 0}]


def solve(c, u, v):
    f = lambda x: c - x * x
    g = lambda x: f(x + 1) if x <= c else 1
    return f(g(u)) - g(f(v))


def check(c, u, v):
    f = lambda x: c - x * x

    def in_range(y):                                     # f falls from c without bound on t ≥ 0
        lo, hi = 0.0, 1e3
        for _ in range(100):
            t = (lo + hi) / 2
            lo, hi = (t, hi) if f(t) > y else (lo, t)
        return abs(f(lo) - y) < 1e-6
    g = lambda x: f(x + 1) if in_range(x) else 1
    return f(g(u)) - g(f(v))
