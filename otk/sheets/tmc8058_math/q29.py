"""ข้อ 29 — 3 · 3024 = 9072, then 2 · 336, then 6 · 42 numbers come first; the 4th that starts with 428 is 42806.

``check`` lists the numbers in order; n is the position."""
from itertools import permutations

PARAMS = {'n': 10000}
ANSWER = 42806
VARIANTS = [{'n': 5000}]


def solve(n=10000):
    left, digits, number = n - 1, list(range(10)), 0
    for size, choices in zip((3024, 336, 42, 6, 1), range(5)):
        k, left = divmod(left, size)
        row = [d for d in digits if d or choices]
        digits.remove(row[k])
        number = 10 * number + row[k]
    return number


def check(n=10000):
    numbers = sorted(int(''.join(p)) for p in permutations('0123456789', 5) if p[0] != '0')
    assert len(numbers) == 27216
    return numbers[n - 1]
