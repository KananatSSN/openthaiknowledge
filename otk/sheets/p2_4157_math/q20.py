"""ข้อ 20 — from 18.00 to 20.00 is 2 hours (option 2).

The answer is the hours from a o'clock to b o'clock. ``check`` ticks the clock an hour at a time."""

PARAMS = {'a': 18, 'b': 20}
ANSWER = 2
VARIANTS = [{'b': 21}, {'a': 19}, {'a': 9, 'b': 10}]


def solve(a=18, b=20):
    return b - a


def check(a=18, b=20):
    h, k = a, 0
    while h != b:
        h += 1
        k += 1
    return k
