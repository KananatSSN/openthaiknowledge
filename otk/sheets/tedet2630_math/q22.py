"""ข้อ 22 — 300 − 2 · 42.

``check`` marks the strip centimetre by centimetre; c is the 42."""
PARAMS = {'c': 42}
ANSWER = 216
VARIANTS = [{'c': 37}]


def solve(c=42):
    return 300 - 2 * c


def check(c=42):
    # a centimetre at x lies on the one at 299 − x; the crease is in the middle
    return sum(min(x, 299 - x) >= c for x in range(300))

