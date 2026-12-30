"""ข้อ 6 — 5,000 − 4,450.

``check`` works with kilograms and grams apart; g is the 450 g."""
PARAMS = {'g': 450}
ANSWER = 550
VARIANTS = [{'g': 380}]


def solve(g=450):
    return 5000 - (4000 + g)


def check(g=450):
    return (5 - 4 - 1) * 1000 + (1000 - g)

