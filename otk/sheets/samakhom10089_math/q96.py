"""ข้อ 96 — 2⁷ ≡ 1 (mod 127), so 2²⁴ ≡ 2³ = 8 and k = 119.

``check`` divides the number itself; n is the exponent."""
PARAMS = {'n': 24}
ANSWER = 119
VARIANTS = [{'n': 40}]


def solve(n=24):
    return 127 - 2 ** (n % 7)


def check(n=24):
    return next(k for k in range(1, 200) if (2 ** n + k) % 127 == 0)
