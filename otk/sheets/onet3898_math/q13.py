"""ข้อ 13 — Cost 510/1.5 = 340; 442 − 340 = 102 are 30 %.

``check`` tries the percentages; s is the 442."""
PARAMS = {'s': 442}
ANSWER = 30
VARIANTS = [{'s': 425}]


def solve(s=442):
    return (s - 340) * 100 / 340


def check(s=442):
    cost = next(c for c in range(1, 510) if 150 * c == 51000)
    return next(p for p in range(100) if cost * (100 + p) == 100 * s)

