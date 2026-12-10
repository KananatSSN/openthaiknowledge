"""ข้อ 14 — 35 notebooks among 8: 4 each with 3 left (option 3).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 35, 'b': 8}
ANSWER = (4, 3)
VARIANTS = [{'a': 38}, {'b': 6}, {'a': 50, 'b': 9}]


def solve(a=35, b=8):
    return divmod(a, b)


def check(a=35, b=8):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
