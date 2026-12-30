"""ข้อ 16 — 897: the hundreds digit cannot be 9.

``check`` tests the numbers; m is the 800."""
PARAMS = {'m': 800}
ANSWER = 897
VARIANTS = [{'m': 600}]


def solve(m=800):
    h = m // 100
    return next(100 * h + 90 + u for u in (7, 9) if u not in (h, 9))


def check(m=800):
    found = [v for v in range(m + 1, m + 100) if v // 10 % 10 == 9 and len(set(str(v))) == 3 and v % 2 and v % 10 > 5]
    return found[0] if len(found) == 1 else None

