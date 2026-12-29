"""ข้อ 25 — 50 − 12 − 8 = 30 choose นิเทศศาสตร์.

``check`` tries the number who choose only that faculty."""

PARAMS = {'n': 50, 'both': 10, 'only_pol': 8, 'neither': 12}
ANSWER = 30
VARIANTS = [{'n': 60}, {'only_pol': 15}, {'neither': 9, 'both': 4}]


def solve(n=50, both=10, only_pol=8, neither=12):
    return n - neither - only_pol


def check(n=50, both=10, only_pol=8, neither=12):
    only, = [k for k in range(n + 1) if k + both + only_pol + neither == n]
    return only + both
