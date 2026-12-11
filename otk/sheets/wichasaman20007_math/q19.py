"""ข้อ 19 — (2) − (3) gives x = 2, and then y + z = 8 (equation (1) agrees: 4 + 24 = 28). With y = t, z = 8 − t, both
in [−10, 10] means −2 ≤ t ≤ 10: 13 solutions.

Right sides ``rhs`` and the range [−R, R]. ``check`` tries every integer triple."""

PARAMS = {'rhs': (28, 12, 10), 'R': 10}
ANSWER = 13
VARIANTS = [{'rhs': (20, 8, 7)}, {'rhs': (31, 13, 11)}, {'R': 5}]


def solve(rhs=(28, 12, 10), R=10):
    r1, r2, r3 = rhs
    x = r2 - r3
    s = r3 - x                               # y + z
    if 2 * x + 3 * s != r1 or abs(x) > R:
        return 0
    lo, hi = max(-R, s - R), min(R, s + R)
    return max(0, hi - lo + 1)


def check(rhs=(28, 12, 10), R=10):
    r = range(-R, R + 1)
    return sum(1 for x in r for y in r for z in r
               if (2 * x + 3 * y + 3 * z, 2 * x + y + z, x + y + z) == tuple(rhs))
