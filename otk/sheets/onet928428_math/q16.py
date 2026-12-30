"""ข้อ 16 — 3 · (−5) − 1 = −16, not −14. The answer is the option number.

``check`` finds x from y; last is the y of option 4."""
PARAMS = {'last': -14}
ANSWER = 4
VARIANTS = [{'last': -16}]


def solve(last=-14):
    pts = ((-2, -7), (-3, -10), (-4, -13), (-5, last))
    return next((k for k, (x, y) in enumerate(pts, 1) if y != 3 * x - 1), None)


def check(last=-14):
    bad = [k for k, (x, y) in enumerate(((-2, -7), (-3, -10), (-4, -13), (-5, last)), 1) if (y + 1) / 3 != x]
    return bad[0] if bad else None

