"""ข้อ 2.3 — equal sides a with base 28 − 2a need 0 < 28 − 2a < 2a: a = 8 to 13, six triangles.

The answer is the count. ``check`` tries every side pair."""

PARAMS = {'p': 28}
ANSWER = 6
VARIANTS = [{'p': 30}, {'p': 12}, {'p': 41}]


def solve(p=28):
    return sum(1 for a in range(1, p) if 0 < p - 2 * a < 2 * a)


def check(p=28):
    return len({(a, b) for a in range(1, p) for b in range(1, p) if 2 * a + b == p and a + a > b})
