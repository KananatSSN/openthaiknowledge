"""ข้อ 14 — 50 sweets in bags of 7: 7 bags with 1 left (option 2).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 50, 'b': 7}
ANSWER = (7, 1)
VARIANTS = [{'a': 55}, {'b': 6}, {'a': 41, 'b': 9}]


def solve(a=50, b=7):
    return divmod(a, b)


def check(a=50, b=7):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
