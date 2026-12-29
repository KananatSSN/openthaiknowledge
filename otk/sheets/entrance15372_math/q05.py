"""ข้อ 5 — 0.85 · 1,000.

``check`` takes two families."""
PARAMS = {'gap': 1000}
ANSWER = 850
VARIANTS = [{'gap': 600}, {'gap': 2000}]


def solve(gap=1000):
    return 0.85 * gap


def check(gap=1000):
    return (200 + 0.85 * (9000 + gap)) - (200 + 0.85 * 9000)
