"""ข้อ 37 — a + 15 = (a − 5)² gives a² − 11a + 10 = 0, so a = 10 (a = 1 would make her −4 five years ago) (option 2).

The answer is the age for f years ahead and p years ago. ``check`` tries ages."""

PARAMS = {'f': 15, 'p': 5}
ANSWER = 10
VARIANTS = [{'f': 25}, {'p': 3, 'f': 27}, {'f': 21, 'p': 9}]
NOTE = 'Ages must be non-negative five years ago, which rules out the root 1.'


def solve(f=15, p=5):
    import math
    # a^2 - (2p + 1) a + p^2 - f = 0
    B, C = -(2 * p + 1), p * p - f
    roots = [(-B + s * math.sqrt(B * B - 4 * C)) / 2 for s in (1, -1)]
    ok = [r for r in roots if r >= p]
    assert len(ok) == 1
    v = ok[0]
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(f=15, p=5):
    for a in range(p, 1000):
        if a + f == (a - p) ** 2:
            return a
    return None
