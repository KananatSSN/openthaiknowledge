"""ข้อ 13 — 38 fish in baskets of 4: 9 baskets with 2 left (option 1).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 38, 'b': 4}
ANSWER = (9, 2)
VARIANTS = [{'a': 39}, {'b': 5}, {'a': 60, 'b': 7}]


def solve(a=38, b=4):
    return divmod(a, b)


def check(a=38, b=4):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
