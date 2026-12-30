"""ข้อ 5 — 99 + 1 = 100. The answer is the option number.

``check`` counts from the start of each option; o holds the start and the change."""
PARAMS = {'o': ((90, 9), (99, 1), (0, 50), (70, 20), (105, -100))}
ANSWER = 2
VARIANTS = [{'o': ((90, 9), (99, 2), (0, 50), (80, 20), (105, -100))}]


def solve(o=((90, 9), (99, 1), (0, 50), (70, 20), (105, -100))):
    return [a + b for a, b in o].index(100) + 1


def check(o=((90, 9), (99, 1), (0, 50), (70, 20), (105, -100))):
    return next(k for k, (a, b) in enumerate(o, 1) if 100 - a == b)

