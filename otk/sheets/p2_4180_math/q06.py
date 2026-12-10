"""ข้อ 6 — 412 + 528 = 940 (option 3).

The answer is a + b. ``check`` adds column by column with carries."""

PARAMS = {'a': 412, 'b': 528}
ANSWER = 940
VARIANTS = [{'b': 589}, {'a': 377}, {'a': 95, 'b': 905}]


def solve(a=412, b=528):
    return a + b


def check(a=412, b=528):
    out, carry, place = 0, 0, 1
    while a or b or carry:
        d = a % 10 + b % 10 + carry
        out += d % 10 * place
        carry = d // 10
        a, b, place = a // 10, b // 10, place * 10
    return out
