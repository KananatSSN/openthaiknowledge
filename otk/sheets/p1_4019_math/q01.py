"""ข้อ 1 — 42 + 18 = 60 (option 2).

The answer is a + b. ``check`` adds column by column with carries."""

PARAMS = {'a': 42, 'b': 18}
ANSWER = 60
VARIANTS = [{'b': 29}, {'a': 55}, {'a': 17, 'b': 36}]


def solve(a=42, b=18):
    return a + b


def check(a=42, b=18):
    out, carry, place = 0, 0, 1
    while a or b or carry:
        d = a % 10 + b % 10 + carry
        out += d % 10 * place
        carry = d // 10
        a, b, place = a // 10, b // 10, place * 10
    return out
