"""ข้อ 10 — 33 pieces at 5 a plate: 6 plates with 3 left (option 2).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 33, 'b': 5}
ANSWER = (6, 3)
VARIANTS = [{'a': 37}, {'b': 4}, {'a': 50, 'b': 9}]


def solve(a=33, b=5):
    return divmod(a, b)


def check(a=33, b=5):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
