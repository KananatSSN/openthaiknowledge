"""ข้อ 13 — 78 − 29 = 49 (option 3).

The answer is a − b. ``check`` subtracts column by column with borrowing."""

PARAMS = {'a': 78, 'b': 29}
ANSWER = 49
VARIANTS = [{'b': 39}, {'a': 91}, {'a': 50, 'b': 7}]


def solve(a=78, b=29):
    return a - b


def check(a=78, b=29):
    out, borrow, place = 0, 0, 1
    while a or b:
        d = a % 10 - b % 10 - borrow
        borrow = 1 if d < 0 else 0
        out += (d + 10 * borrow) * place
        a, b, place = a // 10, b // 10, place * 10
    return out
