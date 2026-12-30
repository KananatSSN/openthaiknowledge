"""ข้อ 7 — 2 · 3 · 2.5 = 15 cubic metres in a second, 18000 in 20 minutes.

``check`` adds the seconds; t is the number of minutes."""
PARAMS = {'t': 20}
ANSWER = 18000
VARIANTS = [{'t': 12}]


def solve(t=20):
    return 900 * t


def check(t=20):
    total = 0.0
    for _ in range(60 * t):
        total += 2 * 3 * 2.5
    return total

