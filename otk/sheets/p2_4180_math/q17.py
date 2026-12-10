"""ข้อ 17 — 594 − 485 = 109 (option 2).

The answer is a − b. ``check`` subtracts column by column with borrowing."""

PARAMS = {'a': 594, 'b': 485}
ANSWER = 109
VARIANTS = [{'b': 399}, {'a': 700}, {'a': 245, 'b': 187}]


def solve(a=594, b=485):
    return a - b


def check(a=594, b=485):
    out, borrow, place = 0, 0, 1
    while a or b:
        d = a % 10 - b % 10 - borrow
        borrow = 1 if d < 0 else 0
        out += (d + 10 * borrow) * place
        a, b, place = a // 10, b // 10, place * 10
    return out
