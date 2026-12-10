"""ข้อ 2 — the eraser runs from the 0 mark to the 3 mark: 3 cm (option 1).

The object lies along a ruler from mark a to mark b. The answer is its length in centimetres. ``check`` counts the centimetre gaps between the marks."""

PARAMS = {'a': 0, 'b': 3}
ANSWER = 3
VARIANTS = [{'b': 5}, {'a': 1, 'b': 7}, {'a': 4, 'b': 12}]


def solve(a=0, b=3):
    return b - a


def check(a=0, b=3):
    return len(range(a, b))
