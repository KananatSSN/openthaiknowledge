"""ข้อ 12 — 22 dolls among 5: 4 each with 2 left (option 1).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 22, 'b': 5}
ANSWER = (4, 2)
VARIANTS = [{'a': 24}, {'b': 6}, {'a': 33, 'b': 4}]


def solve(a=22, b=5):
    return divmod(a, b)


def check(a=22, b=5):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
