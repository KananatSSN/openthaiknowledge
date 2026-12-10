"""ข้อ 11 — 33 pieces on trays of 5: 6 trays with 3 left (option 3).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 33, 'b': 5}
ANSWER = (6, 3)
VARIANTS = [{'a': 37}, {'b': 4}, {'a': 52, 'b': 8}]


def solve(a=33, b=5):
    return divmod(a, b)


def check(a=33, b=5):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
