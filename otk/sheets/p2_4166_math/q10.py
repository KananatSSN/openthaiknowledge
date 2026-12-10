"""ข้อ 10 — 57 sweets in bags of 8: 7 bags, remainder 1 (option 1).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 57, 'b': 8}
ANSWER = (7, 1)
VARIANTS = [{'a': 60}, {'b': 9}, {'a': 34, 'b': 5}]


def solve(a=57, b=8):
    return divmod(a, b)


def check(a=57, b=8):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
