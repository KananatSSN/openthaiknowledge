"""ข้อ 13 — 88 books in 7 boxes: 12 a box, remainder 4 (option 3).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 88, 'b': 7}
ANSWER = (12, 4)
VARIANTS = [{'a': 90}, {'b': 8}, {'a': 75, 'b': 6}]


def solve(a=88, b=7):
    return divmod(a, b)


def check(a=88, b=7):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
