"""ข้อ 33 — g(x) = x + 1 and f⁻¹(−7) = −2.

``check`` solves both by halving."""
PARAMS = {'v': -7}
ANSWER = -1
VARIANTS = [{'v': 9}, {'v': 28}]


def solve(v=-7):
    return next(n for n in range(-20, 21) if n ** 3 + 1 == v) + 1


def check(v=-7):
    def back(y):
        lo, hi = -100.0, 100.0
        for _ in range(200):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if m ** 3 + 1 < y else (lo, m)
        return lo
    x = round(back(v), 9)
    return round(back(x ** 3 + 3 * x * x + 3 * x + 2), 9)
