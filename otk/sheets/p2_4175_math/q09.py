"""ข้อ 9 — 11 cookies among 3: 3 each, remainder 2 (option 2).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 11, 'b': 3}
ANSWER = (3, 2)
VARIANTS = [{'a': 13}, {'b': 4}, {'a': 25, 'b': 6}]


def solve(a=11, b=3):
    return divmod(a, b)


def check(a=11, b=3):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
