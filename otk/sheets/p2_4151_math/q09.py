"""ข้อ 9 — 29 pencils among 3: 9 each with 2 left (option 1).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 29, 'b': 3}
ANSWER = (9, 2)
VARIANTS = [{'a': 31}, {'b': 4}, {'a': 47, 'b': 6}]


def solve(a=29, b=3):
    return divmod(a, b)


def check(a=29, b=3):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
