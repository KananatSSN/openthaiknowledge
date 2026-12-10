"""ข้อ 13 — 30 baht at 4 baht a notebook: 7 notebooks with 2 baht left (option 3).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 30, 'b': 4}
ANSWER = (7, 2)
VARIANTS = [{'a': 35}, {'b': 6}, {'a': 50, 'b': 8}]


def solve(a=30, b=4):
    return divmod(a, b)


def check(a=30, b=4):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
