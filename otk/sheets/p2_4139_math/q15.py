"""ข้อ 15 — 32 baht at 6 baht a ruler: 5 rulers with 2 baht left (option 1).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 32, 'b': 6}
ANSWER = (5, 2)
VARIANTS = [{'a': 40}, {'b': 7}, {'a': 25, 'b': 4}]


def solve(a=32, b=6):
    return divmod(a, b)


def check(a=32, b=6):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
