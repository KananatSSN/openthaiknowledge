"""ข้อ 9 — 45 books at 6 a shelf: 7 shelves with 3 left (option 1).

The answer is (quotient, remainder) of a ÷ b. ``check`` takes b away again and again."""

PARAMS = {'a': 45, 'b': 6}
ANSWER = (7, 3)
VARIANTS = [{'a': 47}, {'b': 7}, {'a': 30, 'b': 4}]


def solve(a=45, b=6):
    return divmod(a, b)


def check(a=45, b=6):
    q = 0
    while a >= b:
        a -= b
        q += 1
    return (q, a)
