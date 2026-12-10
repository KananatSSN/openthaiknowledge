"""ข้อ 3 — 55 + 16 = 71 (option 2).

The answer is a + b. ``check`` adds column by column with carries."""

PARAMS = {'a': 55, 'b': 16}
ANSWER = 71
VARIANTS = [{'b': 29}, {'a': 38}, {'a': 47, 'b': 47}]


def solve(a=55, b=16):
    return a + b


def check(a=55, b=16):
    out, carry, place = 0, 0, 1
    while a or b or carry:
        d = a % 10 + b % 10 + carry
        out += d % 10 * place
        carry = d // 10
        a, b, place = a // 10, b // 10, place * 10
    return out
