"""ข้อ 11 — 17 lotuses in bunches of 8: 2 bunches with 1 left (option 1).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 17, 'b': 8}
ANSWER = (2, 1)
VARIANTS = [{'a': 22}, {'b': 5}, {'a': 40, 'b': 9}]


def solve(a=17, b=8):
    return divmod(a, b)


def check(a=17, b=8):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
