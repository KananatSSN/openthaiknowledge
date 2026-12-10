"""ข้อ 1.4 — the numbers are 15 and 5: their difference is 10, product 75 (statement 2), both odd and neither above 16.

The answer is the true statement. ``check`` tries every pair."""

from fractions import Fraction

PARAMS = {'s': 20, 'q': 3}
ANSWER = 2
VARIANTS = [{'s': 24}, {'q': 4}, {'s': 32, 'q': 7}]


def solve(s=20, q=3):
    y = Fraction(s, q + 1)
    x = q * y
    sts = [x - y == 15, x * y == 75, x % 2 == 0 and y % 2 == 0, max(x, y) > 16]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(s=20, q=3):
    for y in range(1, s):
        x = s - y
        if x == q * y:
            sts = [x - y == 15, x * y == 75, x % 2 == 0 and y % 2 == 0, x > 16 or y > 16]
            ok = [i + 1 for i, s in enumerate(sts) if s]
            return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
    return None
