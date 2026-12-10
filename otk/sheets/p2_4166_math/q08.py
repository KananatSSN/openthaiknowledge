"""ข้อ 8 — 26 pupils in groups of 4: 6 groups, remainder 2 (option 2).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 26, 'b': 4}
ANSWER = (6, 2)
VARIANTS = [{'a': 27}, {'b': 5}, {'a': 45, 'b': 8}]


def solve(a=26, b=4):
    return divmod(a, b)


def check(a=26, b=4):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
