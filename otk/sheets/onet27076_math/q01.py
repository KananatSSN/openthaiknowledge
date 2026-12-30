"""ข้อ 1 — ∛8 − 9 = −7.

``check`` searches the roots; a is the 64."""
PARAMS = {'a': 64}
ANSWER = -7
VARIANTS = [{'a': 729}]


def solve(a=64):
    return round(a ** (1 / 6)) - 9


def check(a=64):
    s = next(k for k in range(100) if k * k == a)
    return next(k for k in range(100) if k ** 3 == s) - next(k for k in range(100) if k * k == (-9) ** 2)

