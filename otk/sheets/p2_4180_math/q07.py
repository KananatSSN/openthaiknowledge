"""ข้อ 7 — 581 + 336 = 917 (option 3).

The answer is a + b. ``check`` adds column by column with carries."""

PARAMS = {'a': 581, 'b': 336}
ANSWER = 917
VARIANTS = [{'b': 349}, {'a': 455}, {'a': 199, 'b': 199}]


def solve(a=581, b=336):
    return a + b


def check(a=581, b=336):
    out, carry, place = 0, 0, 1
    while a or b or carry:
        d = a % 10 + b % 10 + carry
        out += d % 10 * place
        carry = d // 10
        a, b, place = a // 10, b // 10, place * 10
    return out
