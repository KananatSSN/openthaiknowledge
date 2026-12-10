"""ข้อ 1 — 347 + 251 = 598 (option 2).

The answer is a + b. ``check`` adds column by column with carries."""

PARAMS = {'a': 347, 'b': 251}
ANSWER = 598
VARIANTS = [{'b': 342}, {'a': 125}, {'a': 406, 'b': 593}]


def solve(a=347, b=251):
    return a + b


def check(a=347, b=251):
    out, carry, place = 0, 0, 1
    while a or b or carry:
        d = a % 10 + b % 10 + carry
        out += d % 10 * place
        carry = d // 10
        a, b, place = a // 10, b // 10, place * 10
    return out
