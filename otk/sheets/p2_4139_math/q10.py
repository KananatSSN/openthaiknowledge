"""ข้อ 10 — 23 pens among 4 pupils: 5 each with 3 left (option 1).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 23, 'b': 4}
ANSWER = (5, 3)
VARIANTS = [{'a': 26}, {'b': 3}, {'a': 38, 'b': 7}]


def solve(a=23, b=4):
    return divmod(a, b)


def check(a=23, b=4):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
