"""ข้อ 12 — 50 sweets in bags of 7: 7 bags with 1 left (option 1).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 50, 'b': 7}
ANSWER = (7, 1)
VARIANTS = [{'a': 53}, {'b': 6}, {'a': 39, 'b': 8}]


def solve(a=50, b=7):
    return divmod(a, b)


def check(a=50, b=7):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
