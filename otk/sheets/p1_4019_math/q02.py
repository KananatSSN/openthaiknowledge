"""ข้อ 2 — 39 + 43 = 82 (option 3).

The answer is a + b. ``check`` adds column by column with carries."""

PARAMS = {'a': 39, 'b': 43}
ANSWER = 82
VARIANTS = [{'b': 48}, {'a': 27}, {'a': 64, 'b': 35}]


def solve(a=39, b=43):
    return a + b


def check(a=39, b=43):
    out, carry, place = 0, 0, 1
    while a or b or carry:
        d = a % 10 + b % 10 + carry
        out += d % 10 * place
        carry = d // 10
        a, b, place = a // 10, b // 10, place * 10
    return out
