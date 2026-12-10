"""ข้อ 2 — 405 + 513 = 918 (option 2).

The answer is a + b. ``check`` adds column by column with carries."""

PARAMS = {'a': 405, 'b': 513}
ANSWER = 918
VARIANTS = [{'b': 584}, {'a': 299}, {'a': 111, 'b': 888}]


def solve(a=405, b=513):
    return a + b


def check(a=405, b=513):
    out, carry, place = 0, 0, 1
    while a or b or carry:
        d = a % 10 + b % 10 + carry
        out += d % 10 * place
        carry = d // 10
        a, b, place = a // 10, b // 10, place * 10
    return out
