"""ข้อ 5 — 10 − 9.

``check`` compares colour by colour; y is Boom's 5 yellow balloons."""
PARAMS = {'y': 5}
ANSWER = 1
VARIANTS = [{'y': 8}]


def solve(y=5):
    return (5 + y) - (2 + 7)


def check(y=5):
    boom, prae = {'red': 5, 'yellow': y}, {'blue': 2, 'yellow': 7}
    return sum(boom.get(c, 0) - prae.get(c, 0) for c in ('red', 'yellow', 'blue'))

