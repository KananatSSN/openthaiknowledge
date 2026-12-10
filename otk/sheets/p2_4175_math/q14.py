"""ข้อ 14 — 32 doughnuts among 3: 10 each, remainder 2 (option 2).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 32, 'b': 3}
ANSWER = (10, 2)
VARIANTS = [{'a': 34}, {'b': 5}, {'a': 47, 'b': 4}]


def solve(a=32, b=3):
    return divmod(a, b)


def check(a=32, b=3):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
