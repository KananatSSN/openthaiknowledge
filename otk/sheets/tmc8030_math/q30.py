"""ข้อ 30 — The scores are 1.5(4a + b) with a + b ≤ 12; the different values add up to 1560.

``check`` marks the scores one question at a time; n is the 12."""
PARAMS = {'n': 12}
ANSWER = 1560
VARIANTS = [{'n': 5}]


def solve(n=12):
    return 1.5 * sum({4 * a + b for a in range(n + 1) for b in range(n + 1 - a)})


def check(n=12):
    scores = {0.0}
    for _ in range(n):
        scores = {s + p for s in scores for p in (0, 1.5, 6)}
    return sum(scores)
