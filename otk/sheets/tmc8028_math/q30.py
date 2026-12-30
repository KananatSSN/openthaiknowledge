"""ข้อ 30 — The scores are 1.5(4a + b) with a + b ≤ 12: of 0, 1, …, 48 only 43, 46 and 47 are missing, so there are 46.

``check`` adds the marks one question at a time; q is the 12."""
PARAMS = {'q': 12}
ANSWER = 46
VARIANTS = [{'q': 10}]


def solve(q=12):
    return len({4 * a + b for a in range(q + 1) for b in range(q + 1 - a)})


def check(q=12):
    scores = {0.0}
    for _ in range(q):
        scores = {s + m for s in scores for m in (0, 1.5, 6)}
    return len(scores)
