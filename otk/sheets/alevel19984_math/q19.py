"""ข้อ 19 — The totals are 780, 675 without x₁ and 560 without both, so x₁ = 105, x₂ = 115 and they differ by 10.

``check`` builds data with these means."""

PARAMS = {'mean': 78, 'both': 70, 'one': 75}
ANSWER = 10
VARIANTS = [{'mean': 80}, {'both': 72}, {'one': 76}]


def solve(mean=78, both=70, one=75):
    x1 = 10 * mean - 9 * one
    x2 = 9 * one - 8 * both
    return abs(x1 - x2)


def check(mean=78, both=70, one=75):
    rest = [both] * 8
    x2 = next(x for x in range(-500, 1000) if sum(rest) + x == 9 * one)
    x1 = next(x for x in range(-500, 1000) if sum(rest) + x2 + x == 10 * mean)
    return abs(x1 - x2)
