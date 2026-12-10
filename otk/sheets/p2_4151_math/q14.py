"""ข้อ 14 — 31 cookies in bags of 4: 7 bags with 3 left (option 2).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 31, 'b': 4}
ANSWER = (7, 3)
VARIANTS = [{'a': 30}, {'b': 6}, {'a': 45, 'b': 8}]


def solve(a=31, b=4):
    return divmod(a, b)


def check(a=31, b=4):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
