"""ข้อ 24 — All but 10 can be made.

``check`` tries all signs; d lists the dice."""
from itertools import product

PARAMS = {'d': (2, 3, 6)}
ANSWER = 10
VARIANTS = [{'d': (2, 3, 5)}]


def solve(d=(2, 3, 6)):
    a, b, c = d
    made = {a, b, c, a + b, a + c, b + c, abs(a - b), abs(a - c), abs(b - c), a + b + c, abs(a + b - c), abs(a - b + c), abs(b + c - a)}
    left = set(range(1, 11)) - made
    return left.pop() if len(left) == 1 else None


def check(d=(2, 3, 6)):
    made = {sum(s * v for s, v in zip(t, d)) for t in product((-1, 0, 1), repeat=3)}
    left = [k for k in range(1, 11) if k not in made]
    return left[0] if len(left) == 1 else None

