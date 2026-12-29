"""ข้อ 7 — f(g(3)) = f(f⁻¹(3)) = 3; f(−6) = −7 and g(−7) = 7: 10.

``check`` finds f⁻¹ by halving an interval."""
PARAMS = {'p': 3, 'q': -6}
ANSWER = 10
VARIANTS = [{'p': 5}, {'q': -9}]


def solve(p=3, q=-6):
    inner = q ** 3 / 27 + 1
    return p + (abs(inner) if inner < 0 else q)


def check(p=3, q=-6):
    def f(x):
        return x ** 3 / 27 + 1

    def g(x):
        if x < 0:
            return abs(x)
        lo, hi = -100.0, 100.0
        for _ in range(100):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if f(mid) < x else (lo, mid)
        return lo
    return f(g(p)) + g(f(q))
