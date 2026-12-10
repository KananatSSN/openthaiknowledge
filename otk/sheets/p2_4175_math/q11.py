"""ข้อ 11 — 100 baht at 9 baht a day: 11 days, remainder 1 baht (option 1).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 100, 'b': 9}
ANSWER = (11, 1)
VARIANTS = [{'a': 95}, {'b': 8}, {'a': 50, 'b': 7}]


def solve(a=100, b=9):
    return divmod(a, b)


def check(a=100, b=9):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
