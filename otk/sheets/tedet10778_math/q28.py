"""ข้อ 28 — 15² = 225 and 12 + 52 = 64.

``check`` tries all digits; s is the sum 64."""
from itertools import permutations

PARAMS = {'s': 64}
ANSWER = 8
VARIANTS = [{'s': 38}]


def solve(s=64):
    for n in range(10, 32):                      # n = AC
        a, c = divmod(n, 10)
        b = (s - 10 * a - 10 * c) // 2
        if n * n == 110 * b + c and 10 * (a + c) + 2 * b == s:
            return a + b + c
    return None


def check(s=64):
    out = {a + b + c for a, b, c in permutations(range(10), 3) if a and b and c and 10 * a + b + 10 * c + b == s and str((10 * a + c) ** 2) == f'{b}{b}{c}'}
    return out.pop() if len(out) == 1 else None

