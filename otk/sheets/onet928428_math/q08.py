"""ข้อ 8 — 22/7 · 7² · 5 = 770.

``check`` fills the cylinder with thin rings; h is the height."""
PARAMS = {'h': 5}
ANSWER = 770
VARIANTS = [{'h': 6}]


def solve(h=5):
    return 22 * 7 * h


def check(h=5):
    n = 700
    return round(sum(2 * 22 / 7 * (i + 0.5) * 7 / n * 7 / n for i in range(n)) * h, 6)

