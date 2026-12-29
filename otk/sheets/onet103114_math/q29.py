"""ข้อ 29 — The mean is the middle, 1490, and 6s = 180 gives s = 30 and s² = 900.

The answer is (mean, variance). ``check`` tries whole s."""

PARAMS = {'lo': 1400, 'hi': 1580}
ANSWER = (1490, 900)
VARIANTS = [{'hi': 1700}, {'lo': 1310}, {'lo': 20, 'hi': 80}]


def solve(lo=1400, hi=1580):
    return ((lo + hi) / 2, ((hi - lo) / 6) ** 2)


def check(lo=1400, hi=1580):
    s, = [s for s in range(1, 1000) if lo + 6 * s == hi]
    return (lo + 3 * s, s * s)
