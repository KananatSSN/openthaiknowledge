"""ข้อ 30 — 3 · (9 − 4) = 15 cm² of paper edge, divided by 0.02 cm.

``check`` adds the rounds of the paper; r is the outer diameter."""
PARAMS = {'r': 6}
ANSWER = 750
VARIANTS = [{'r': 8}]


def solve(r=6):
    return 3 * (r * r - 16) * 100 // (4 * 2)


def check(r=6):
    rounds = (r - 4) * 100 // (2 * 2)
    return round(sum(3 * (4 + 0.04 * k + 0.02) for k in range(rounds)), 6)
