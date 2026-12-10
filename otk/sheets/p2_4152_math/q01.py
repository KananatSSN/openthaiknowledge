"""ข้อ 1 — the pen runs from the 0 mark to the 11 mark: 11 cm (option 3).

The object lies along a ruler from mark a to mark b. The answer is its length in centimetres. ``check`` counts the centimetre gaps between the marks."""

PARAMS = {'a': 0, 'b': 11}
ANSWER = 11
VARIANTS = [{'b': 14}, {'a': 2}, {'a': 3, 'b': 9}]


def solve(a=0, b=11):
    return b - a


def check(a=0, b=11):
    return len(range(a, b))
