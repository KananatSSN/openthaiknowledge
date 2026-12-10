"""ข้อ 9 — 30 lotuses in bunches of 4: 7 bunches, remainder 2 (option 3).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 30, 'b': 4}
ANSWER = (7, 2)
VARIANTS = [{'a': 31}, {'b': 7}, {'a': 50, 'b': 9}]


def solve(a=30, b=4):
    return divmod(a, b)


def check(a=30, b=4):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
