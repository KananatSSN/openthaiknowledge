"""ข้อ 12 — 849 − 531 = 318 (option 2).

The answer is a − b. ``check`` subtracts column by column with borrowing."""

PARAMS = {'a': 849, 'b': 531}
ANSWER = 318
VARIANTS = [{'b': 567}, {'a': 900}, {'a': 612, 'b': 345}]


def solve(a=849, b=531):
    return a - b


def check(a=849, b=531):
    out, borrow, place = 0, 0, 1
    while a or b:
        d = a % 10 - b % 10 - borrow
        borrow = 1 if d < 0 else 0
        out += (d + 10 * borrow) * place
        a, b, place = a // 10, b // 10, place * 10
    return out
