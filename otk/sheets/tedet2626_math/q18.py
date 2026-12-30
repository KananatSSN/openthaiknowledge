"""ข้อ 18 — 27 + 36.

``check`` reads the drawings as nested lists; k is the number of circles in the first drawing."""
PARAMS = {'k': 3}
ANSWER = 63
VARIANTS = [{'k': 2}]


def solve(k=3):
    return (3 * k) * 3 + (3 * 3 + 3) * 3


def check(k=3):
    def value(inside):
        # an empty circle is 3, a circle around others is three times their sum
        return 3 * sum(map(value, inside)) if inside else 3
    return value([[]] * k) + value([[[]], []])

