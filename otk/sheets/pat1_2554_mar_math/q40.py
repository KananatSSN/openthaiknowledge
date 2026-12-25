"""ข้อ 40 — five steps of at least 1 add to at most 5, so every step is 1 and aₙ = n. Each term of the sum is 6, and so is the limit.

``a1`` and ``c`` are the 1 and 6. ``check`` builds the sequence and takes the mean."""
from fractions import Fraction

PARAMS = {'a1': 1, 'c': 6}
ANSWER = 6
VARIANTS = [{'a1': 4}, {'c': 0}, {'a1': -2, 'c': 10}]


def solve(a1, c):
    return a1 - 1 + c


def check(a1, c):
    a = [a1]
    while len(a) < 300:
        a.append(a[-1] + 1)                               # the least step
    assert all(a[k + 5] <= a[k] + 5 for k in range(295))  # already the most that is allowed
    return Fraction(sum(v + c - k for k, v in enumerate(a, 1)), 300)
