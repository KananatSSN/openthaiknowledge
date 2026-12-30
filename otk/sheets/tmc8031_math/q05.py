"""ข้อ 5 — 2⁸¹ · 4⁹ = 2⁹⁹ = 8³³, and 33 is a multiple of 11.

``check`` divides the number by 8 again and again and tests the options; e is the exponent 3⁴."""
PARAMS = {'e': 81}
ANSWER = 'ก'
VARIANTS = [{'e': 87}]


def solve(e=81):
    x = (e + 18) // 3
    return ', '.join(k for k, d in zip('กขคง', (11, 7, 5, 2)) if x % d == 0)


def check(e=81):
    n, x = 2 ** e * 4 ** 9, 0
    while n % 8 == 0:
        n //= 8
        x += 1
    assert n == 1
    return ', '.join(k for k, d in zip('กขคง', (11, 7, 5, 2)) if x in range(0, 200, d))
