"""ข้อ 39 — 62 = 59.5 + 10(12.5 − (17 − f))/f gives 0.75f = 4.5, f = 6.

``check`` tries every frequency in the grouped median."""
PARAMS = {'above': 8}
ANSWER = 6
VARIANTS = [{'above': 5}]


def solve(above=8):
    return (25 - above - 12.5) / 0.75


def check(above=8):
    return next(f for f in range(1, 26 - above) if abs(59.5 + 10 * (12.5 - (25 - above - f)) / f - 62) < 1e-9)
