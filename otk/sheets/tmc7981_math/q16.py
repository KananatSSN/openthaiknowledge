"""ข้อ 16 — yx² − x + y − 1 = 0 has real x for 4y² − 4y − 1 ≤ 0; the ends have sum 1 and product −1/4, so a² + b² = 3/2.

``check`` finds the ends by ternary search; p is the 1 in x + 1."""
PARAMS = {'p': 1}
ANSWER = 1.5
VARIANTS = [{'p': 2}]


def solve(p=1):
    # 4y² − 4py − 1 = 0
    return p * p + 1 / 2


def check(p=1):
    def f(x):
        return (x + p) / (x * x + 1)

    def top(s, lo, hi):
        for _ in range(300):
            a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
            lo, hi = (a, hi) if s * f(a) < s * f(b) else (lo, b)
        return f(lo)
    return round(top(1, -p, 3.0) ** 2 + top(-1, -6.0, -p) ** 2, 9)
