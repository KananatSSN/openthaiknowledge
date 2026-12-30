"""ข้อ 17 — 58.5 = 9 · 6 + 3 · 1.5, 61.5 = 10 · 6 + 1.5, 63 = 10 · 6 + 2 · 1.5, 66 = 11 · 6 fit in 12 questions; 69 needs 13: four.

``check`` lists all results; n is the number of questions."""
PARAMS = {'n': 12}
ANSWER = 4
VARIANTS = [{'n': 11}]


def solve(n=12):
    # in units of 1.5: s = 4a + b with the fewest questions s // 4 + s % 4
    return sum(s // 4 + s % 4 <= n for s in (39, 41, 42, 44, 46))


def check(n=12):
    scores = {12 * a + 3 * b for a in range(n + 1) for b in range(n + 1 - a)}
    return sum(round(2 * s) in scores for s in (58.5, 61.5, 63, 66, 69))
