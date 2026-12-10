"""ข้อ 8 — 838 + 154 = 992 (option 3).

The answer is a + b. ``check`` adds column by column with carries."""

PARAMS = {'a': 838, 'b': 154}
ANSWER = 992
VARIANTS = [{'b': 161}, {'a': 709}, {'a': 48, 'b': 952}]


def solve(a=838, b=154):
    return a + b


def check(a=838, b=154):
    out, carry, place = 0, 0, 1
    while a or b or carry:
        d = a % 10 + b % 10 + carry
        out += d % 10 * place
        carry = d // 10
        a, b, place = a // 10, b // 10, place * 10
    return out
