"""ข้อ 15 — 32 roses at 9 a vase: 3 vases with 5 left (option 1).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 32, 'b': 9}
ANSWER = (3, 5)
VARIANTS = [{'a': 40}, {'b': 7}, {'a': 26, 'b': 4}]


def solve(a=32, b=9):
    return divmod(a, b)


def check(a=32, b=9):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
