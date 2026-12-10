"""ข้อ 12 — a bottle holds 1 litre and a jug 2 litres, so 2 bottles hold the same as 1 jug (option 1).

The answer is the relation (<, = or >) between k bottles and one jug. ``check`` pours bottles into the jug a litre at a time."""

PARAMS = {'bottle': 1, 'jug': 2, 'k': 2}
ANSWER = "="
VARIANTS = [{'k': 3}, {'k': 1}, {'bottle': 2, 'jug': 5, 'k': 2}]


def solve(bottle=1, jug=2, k=2):
    a = k * bottle
    return '<' if a < jug else '>' if a > jug else '='


def check(bottle=1, jug=2, k=2):
    left = jug
    for _ in range(k):
        left -= bottle
    return '=' if left == 0 else ('<' if left > 0 else '>')
