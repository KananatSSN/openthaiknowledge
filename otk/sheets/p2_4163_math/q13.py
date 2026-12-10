"""ข้อ 13 — 19 cartons at 3 a day: 6 days with 1 left (option 2).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 19, 'b': 3}
ANSWER = (6, 1)
VARIANTS = [{'a': 20}, {'b': 4}, {'a': 33, 'b': 5}]


def solve(a=19, b=3):
    return divmod(a, b)


def check(a=19, b=3):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
