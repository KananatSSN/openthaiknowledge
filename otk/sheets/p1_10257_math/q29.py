"""ข้อ 29 — working back from 16: before the snack he had 46; father doubled it from 23; before the toy he had 23 + 25 = 48.

He spent a, then the amount was doubled, then he spent b and kept `left`. The answer is the starting money. ``check`` tries starting amounts forward."""

PARAMS = {'a': 25, 'b': 30, 'left': 16}
ANSWER = 48
VARIANTS = [{'left': 20}, {'b': 40}, {'a': 10, 'b': 12, 'left': 8}]


def solve(a=25, b=30, left=16):
    q, r = divmod(left + b, 2)
    return q + a if r == 0 else None


def check(a=25, b=30, left=16):
    hits = [x for x in range(0, 1000) if (x - a) * 2 - b == left and x >= a]
    return hits[0] if len(hits) == 1 else None
