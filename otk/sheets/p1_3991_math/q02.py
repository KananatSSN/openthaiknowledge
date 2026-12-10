"""ข้อ 2 — of 5 motorbikes in a row, the middle one is the 3rd (option 2).

The answer is the position of the middle of an odd number of things. ``check`` takes one off each end until one is left."""

PARAMS = {'n': 5}
ANSWER = 3
VARIANTS = [{'n': 7}, {'n': 3}, {'n': 9}]


def solve(n=5):
    return (n + 1) // 2 if n % 2 else None


def check(n=5):
    lo, hi = 1, n
    while lo < hi:
        lo, hi = lo + 1, hi - 1
    return lo if lo == hi else None
