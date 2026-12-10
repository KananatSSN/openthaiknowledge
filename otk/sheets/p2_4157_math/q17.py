"""ข้อ 17 — from 14.00 to 16.00 is 2 hours (option 2).

The answer is the hours from a o'clock to b o'clock. ``check`` ticks the clock an hour at a time."""

PARAMS = {'a': 14, 'b': 16}
ANSWER = 2
VARIANTS = [{'b': 17}, {'a': 13}, {'a': 8, 'b': 12}]


def solve(a=14, b=16):
    return b - a


def check(a=14, b=16):
    h, k = a, 0
    while h != b:
        h += 1
        k += 1
    return k
