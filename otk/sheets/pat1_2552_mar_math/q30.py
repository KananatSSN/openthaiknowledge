"""ข้อ 30 — in pairs: (a₁ + a₂)(1 + 2 + 4 + 8 + 16) = 31, so a₁ + a₂ = 1 and the 1276 pairs of 2552 terms add to 2¹²⁷⁶ − 1.

The answer is the exponent k in 2ᵏ − 1. 2552 is ``n``. ``check`` adds the terms for one sequence of this kind."""
PARAMS = {'n': 2552}
ANSWER = 1276
VARIANTS = [{'n': 10}, {'n': 4}, {'n': 100}]


def solve(n):
    return n // 2


def check(n):
    a, b = -4, 5                                          # any two numbers with the sum 1
    first, total = 0, 0
    for k in range(max(n, 10)):
        first += a if k < 10 else 0
        total += a if k < n else 0
        a, b = b, 2 * a
    assert first == 31
    k = (total + 1).bit_length() - 1
    return k if 2 ** k == total + 1 else None
