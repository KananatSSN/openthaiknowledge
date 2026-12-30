"""ข้อ 22 — 100 + 300 − 80.

``check`` plays question by question; r is the 3 right answers."""
PARAMS = {'r': 3}
ANSWER = 320
VARIANTS = [{'r': 2}]


def solve(r=3):
    return 100 + 100 * r - 20 * 4


def check(r=3):
    score = 100
    for right in [True] * r + [False] * 4:
        score += 100 if right else -20
    return score

