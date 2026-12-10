"""ข้อ 28 — three reels of five fruits with exactly two alike: C(3, 2)·5·4 = 60.

The answer is the count. ``check`` lists all outcomes."""

PARAMS = {'fruits': 5, 'reels': 3}
ANSWER = 60
VARIANTS = [{'fruits': 4}, {'fruits': 8}, {'fruits': 3}]


def solve(fruits=5, reels=3):
    return 3 * fruits * (fruits - 1)


def check(fruits=5, reels=3):
    from itertools import product
    return sum(1 for t in product(range(fruits), repeat=reels) if len(set(t)) == 2)
