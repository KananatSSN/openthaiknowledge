"""ข้อ 30 — The scores are 1.5(4a + b) with a + b ≤ 12: 46 different ones, and 2568 = 55 · 46 + 38, so 56 pupils.

``check`` marks the scores one question at a time and spreads the pupils evenly; pupils is the 2568."""
PARAMS = {'pupils': 2568}
ANSWER = 56
VARIANTS = [{'pupils': 1000}]


def solve(pupils=2568):
    kinds = len({4 * a + b for a in range(13) for b in range(13 - a)})
    return (pupils - 1) // kinds + 1


def check(pupils=2568):
    scores = {0.0}
    for _ in range(12):
        scores = {s + p for s in scores for p in (0, 1.5, 6)}
    seats = dict.fromkeys(scores, 0)
    order = sorted(scores)
    for k in range(pupils):
        seats[order[k % len(order)]] += 1
    return max(seats.values())
