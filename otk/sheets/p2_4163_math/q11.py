"""ข้อ 11 — 29 limes in piles of 4: 7 piles with 1 left (option 2).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 29, 'b': 4}
ANSWER = (7, 1)
VARIANTS = [{'a': 31}, {'b': 5}, {'a': 44, 'b': 6}]


def solve(a=29, b=4):
    return divmod(a, b)


def check(a=29, b=4):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
