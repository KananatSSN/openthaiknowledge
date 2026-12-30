"""ข้อ 27 — x runs through the divisors of 2013 with both signs, so the sum is 0.

``check`` tests all whole numbers; positive = True keeps only positive x."""
PARAMS = {'positive': False}
ANSWER = 0
VARIANTS = [{'positive': True}]


def solve(positive=False):
    # 2013 = 3 · 11 · 61
    return 4 * 12 * 62 if positive else 0


def check(positive=False):
    return sum(x for x in range(1 if positive else -2013, 2014) if x and 2013 % x == 0)
