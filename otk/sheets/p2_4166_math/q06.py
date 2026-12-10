"""ข้อ 6 — 48 custard apples in bags of 5: 9 bags, remainder 3 (option 1).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 48, 'b': 5}
ANSWER = (9, 3)
VARIANTS = [{'a': 49}, {'b': 6}, {'a': 33, 'b': 7}]


def solve(a=48, b=5):
    return divmod(a, b)


def check(a=48, b=5):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
