"""ข้อ 26 — 72 > 7E gives E = 0 or 1, and 91 > 85 > 80 > 72.

``check`` tries all digits; u is the units digit 5 of Tim's points."""
PARAMS = {'u': 5}
ANSWER = 85
VARIANTS = [{'u': 7}]


def solve(u=5):
    return 80 + u


def check(u=5):
    found = {10 * b + u for a in range(1, 10) for b in range(1, 10) for c in range(1, 10) for d in range(1, 10) for e in range(10) if len({a, b, c, d, e}) >= 4 and 10 * a + 1 > 10 * b + u > 10 * c > 10 * d + 2 > 70 + e}
    return found.pop() if len(found) == 1 else None

