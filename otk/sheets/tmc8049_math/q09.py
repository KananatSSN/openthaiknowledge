"""ข้อ 9 — Squaring three times multiplies the exponent by 8: (2⁵)⁸ = 2⁴⁰. The answer is the exponent.

``check`` squares the number and halves the result; n is the number of f's."""
PARAMS = {'n': 3}
ANSWER = 40
VARIANTS = [{'n': 2}]


def solve(n=3):
    return 5 * 2 ** n


def check(n=3):
    v, e = 32, 0
    for _ in range(n):
        v *= v
    while v > 1:
        assert v % 2 == 0
        v //= 2
        e += 1
    return e
