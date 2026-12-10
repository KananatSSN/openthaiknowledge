"""ข้อ 15 — equal sides a and base 20 − 2a need 0 < 20 − 2a < 2a: a = 6, 7, 8, 9, four triangles.

The answer is the count. ``check`` tries every pair of sides."""

PARAMS = {'p': 20}
ANSWER = 4
VARIANTS = [{'p': 24}, {'p': 12}, {'p': 31}]


def solve(p=20):
    return sum(1 for a in range(1, p) if 0 < p - 2 * a < 2 * a)


def check(p=20):
    return len({(a, b) for a in range(1, p) for b in range(1, p) if 2 * a + b == p and b < 2 * a})
