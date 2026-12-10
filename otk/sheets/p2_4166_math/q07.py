"""ข้อ 7 — 52 tables in rows of 8: 6 rows, remainder 4 (option 3).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 52, 'b': 8}
ANSWER = (6, 4)
VARIANTS = [{'a': 53}, {'b': 7}, {'a': 40, 'b': 6}]


def solve(a=52, b=8):
    return divmod(a, b)


def check(a=52, b=8):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
