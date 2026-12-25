"""ข้อ 20 — the best corner is (2, 6): 180 + 1800 = 1980 baht.

``cotton`` and ``silk`` are the prices. ``check`` tries all whole pairs."""
PARAMS = {'cotton': 90, 'silk': 300}
ANSWER = 1980
VARIANTS = [{'cotton': 700}, {'cotton': 400}, {'cotton': 10, 'silk': 50}]


def solve(cotton, silk):
    return max(cotton * x + silk * y for x, y in ((0, 0), (6, 0), (4, 4), (2, 6), (0, 6)))


def check(cotton, silk):
    return max(cotton * x + silk * y for x in range(13) for y in range(7) if 2 * x + y <= 12 and x + y <= 8)
