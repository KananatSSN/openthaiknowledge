"""ข้อ 10 — 28 cartons at 3 a day: 9 days with 1 left (option 3).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 28, 'b': 3}
ANSWER = (9, 1)
VARIANTS = [{'a': 29}, {'b': 4}, {'a': 50, 'b': 7}]


def solve(a=28, b=3):
    return divmod(a, b)


def check(a=28, b=3):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
