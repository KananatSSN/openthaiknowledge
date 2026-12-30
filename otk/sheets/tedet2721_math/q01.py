"""ข้อ 1 — 30 · 40 · 25 cm³.

``check`` takes half of the full volume; h is the height."""
PARAMS = {'h': 50}
ANSWER = 30
VARIANTS = [{'h': 60}]


def solve(h=50):
    return 30 * 40 * (h // 2) // 1000


def check(h=50):
    return 30 * 40 * h / 1000 / 2

