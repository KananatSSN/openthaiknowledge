"""ข้อ 45 — 1600/x + x is least at x = 40: 80/400 of a litre a kilometre.

``check`` tries many speeds."""
PARAMS = {'km': 600, 'k': 1600}
ANSWER = 1200
VARIANTS = [{'km': 400}, {'k': 2500}]


def solve(km=600, k=1600):
    return 2 * k ** 0.5 / 400 * km * 10


def check(km=600, k=1600):
    return min((k / x + x) / 400 * km * 10 for x in (i / 4 for i in range(4, 800)))
