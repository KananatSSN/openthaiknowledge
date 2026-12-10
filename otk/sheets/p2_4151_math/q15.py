"""ข้อ 15 — 14 hair clips in bags of 3: 4 bags with 2 left (option 2).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 14, 'b': 3}
ANSWER = (4, 2)
VARIANTS = [{'a': 16}, {'b': 5}, {'a': 29, 'b': 9}]


def solve(a=14, b=3):
    return divmod(a, b)


def check(a=14, b=3):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
