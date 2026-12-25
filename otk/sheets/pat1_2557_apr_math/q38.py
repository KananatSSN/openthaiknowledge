"""ข้อ 38 — by inclusion and exclusion on blocks of P and of T: 340.

There are p letters P, t letters T and a letters A; no two P's and no two T's are neighbours. ``check`` builds the rows one
letter at a time."""
from math import comb, factorial

PARAMS = {'p': 3, 't': 3, 'a': 3}
ANSWER = 340
VARIANTS = [{'p': 2, 't': 2, 'a': 2}, {'a': 1}, {'p': 4, 't': 2}]


def solve(p, t, a):
    rows = lambda i, j: factorial(i + j + a) // (factorial(i) * factorial(j) * factorial(a))
    return sum((-1) ** (p - i + t - j) * comb(p - 1, i - 1) * comb(t - 1, j - 1) * rows(i, j)
               for i in range(1, p + 1) for j in range(1, t + 1))


def check(p, t, a):
    def count(left, last):
        if not any(left):
            return 1
        total = 0
        for i, n in enumerate(left):
            if n and not (i == last and i < 2):
                total += count(left[:i] + (n - 1,) + left[i + 1:], i)
        return total
    return count((p, t, a), None)
