"""ข้อ 26 — f(t) = |1 − t|, so f(5) = 4.

``t`` is the 5. ``check`` finds x with x⁵ = t and evaluates h."""
PARAMS = {'t': 5}
ANSWER = 4
VARIANTS = [{'t': 0}, {'t': -3}, {'t': 32}]


def solve(t):
    return abs(1 - t)


def check(t):
    lo, hi = -10.0, 10.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if x ** 5 < t else (lo, x)
    return abs(1 - lo ** 5)
