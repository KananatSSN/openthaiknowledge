"""ข้อ 52 — f(x) = 1 + A(x − 1): 1 + A³ = 2 + 6/A gives A⁴ − A = 6, and A⁴ + B = A⁴ − A + 1 = 7.

``check`` finds A by bisection."""
PARAMS = {'v': 4}
ANSWER = 7
VARIANTS = [{'v': 5}]


def solve(v=4):
    return 2 * (v - 1) + 1


def check(v=4):
    def gap(a):
        b = 1 - a
        x = 2
        for _ in range(3):
            x = a * x + b
        return x - 2 * (v - b) / a
    lo, hi = 0.1, 10.0
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if gap(a) < 0 else (lo, a)
    return lo ** 4 + 1 - lo
