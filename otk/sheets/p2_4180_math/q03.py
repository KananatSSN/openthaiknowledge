"""ข้อ 3 — 138 + 740 = 878 (option 1).

The answer is a + b. ``check`` adds column by column with carries."""

PARAMS = {'a': 138, 'b': 740}
ANSWER = 878
VARIANTS = [{'b': 769}, {'a': 205}, {'a': 64, 'b': 37}]


def solve(a=138, b=740):
    return a + b


def check(a=138, b=740):
    out, carry, place = 0, 0, 1
    while a or b or carry:
        d = a % 10 + b % 10 + carry
        out += d % 10 * place
        carry = d // 10
        a, b, place = a // 10, b // 10, place * 10
    return out
