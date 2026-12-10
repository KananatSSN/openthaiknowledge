"""ข้อ 12 — 59 birds in 6 cages: 9 a cage with 5 left (option 3).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 59, 'b': 6}
ANSWER = (9, 5)
VARIANTS = [{'a': 62}, {'b': 7}, {'a': 45, 'b': 4}]


def solve(a=59, b=6):
    return divmod(a, b)


def check(a=59, b=6):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
