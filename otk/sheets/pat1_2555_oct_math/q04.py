"""ข้อ 4 — A = {−8, …, 1}. |x² − x − 1| ≤ 1 at x = −1, 0, 1, 2, so A ∩ B = {−8, …, −2} has 7 members: true. A − B = {−1, 0, 1}: ข is wrong.

``c`` is the 9 and ``n`` the 7. The answer is (ก, ข). ``check`` tries whole numbers."""
from math import ceil, floor

PARAMS = {'c': 9, 'n': 7}
ANSWER = (True, False)
VARIANTS = [{'c': 11}, {'c': 4}, {'c': 3, 'n': 4}]


def solve(c, n):
    A = range(ceil((-7 - c) / 2), floor((c - 7) / 2) + 1)
    out = [x for x in A if x in (-1, 0, 1, 2)]
    return len(A) - len(out) == n, not out


def check(c, n):
    A = {x for x in range(-100, 100) if abs(2 * x + 7) <= c}
    B = {x for x in range(-100, 100) if abs(x * x - x - 1) > 1}
    return len(A & B) == n, not A - B
