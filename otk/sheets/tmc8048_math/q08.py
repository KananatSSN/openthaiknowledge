"""ข้อ 8 — 2⁶ · 5¹⁰ · 2² · 3² = 10⁸ · 225, which has 11 digits.

``check`` writes the number out; e is the exponent of 2."""
PARAMS = {'e': 6}
ANSWER = 11
VARIANTS = [{'e': 12}]


def solve(e=6):
    tens = min(e + 2, 10)
    return len(str(2 ** (e + 2 - tens) * 5 ** (10 - tens) * 9)) + tens


def check(e=6):
    n, digits = 2 ** e * 5 ** 5 * 5 ** 5 * 6 ** 2, 0
    while n:
        n //= 10
        digits += 1
    return digits
