"""ข้อ 9 — ข runs 3.7 km, which is half of ค's distance less 0.75: ค runs 8.9 km, 4.0 km more than ก.

The answer is ค − ก in km. Distances are in metres. ``check`` tries ค's distance."""

PARAMS = {'a': 4900, 'less': 1200, 'short': 750}
ANSWER = 4.0
VARIANTS = [{'less': 900}, {'short': 500}, {'a': 6000}]
TOL = 1e-9


def solve(a=4900, less=1200, short=750):
    b = a - less
    c = 2 * (b + short)
    return (c - a) / 1000


def check(a=4900, less=1200, short=750):
    b = a - less
    c = next(c for c in range(0, 10 ** 5) if b == c / 2 - short)
    return (c - a) / 1000
