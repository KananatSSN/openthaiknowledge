"""ข้อ 12 — 14,500 − 3 × 2,500 = 7,000 baht (option 4).

The answer is what is left. ``check`` pays month by month."""

PARAMS = {'have': 14500, 'rent': 2500, 'months': 3}
ANSWER = 7000
VARIANTS = [{'months': 4}, {'rent': 3000}, {'have': 20000, 'rent': 4500, 'months': 2}]


def solve(have=14500, rent=2500, months=3):
    return have - rent * months


def check(have=14500, rent=2500, months=3):
    for _ in range(months):
        have -= rent
    return have
