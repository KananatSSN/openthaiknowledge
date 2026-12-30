"""ข้อ 19 — 10⁶ and higher powers are divisible by 64, so each factor leaves −1 and the product −1, that is 63.

``check`` multiplies the numbers; m is the 64."""
PARAMS = {'m': 64}
ANSWER = 63
VARIANTS = [{'m': 32}]


def solve(m=64):
    assert 10 ** 99 % m == 0
    return (-1) ** 3 % m


def check(m=64):
    return int('9' * 99) * int('9' * 100) * int('9' * 101) % m

