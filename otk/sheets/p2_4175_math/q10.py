"""ข้อ 10 — 45 motorbikes in rows of 6: 7 rows, remainder 3 (option 2).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 45, 'b': 6}
ANSWER = (7, 3)
VARIANTS = [{'a': 47}, {'b': 7}, {'a': 30, 'b': 8}]


def solve(a=45, b=6):
    return divmod(a, b)


def check(a=45, b=6):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
