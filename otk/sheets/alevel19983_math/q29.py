"""ข้อ 29 — 3i + 5j with i ≤ 25 and j ≤ 5 takes 93 different values from 0 to 100.

``check`` adds one question at a time to a set of reachable scores."""

PARAMS = {'many': 25, 'low': 3, 'few': 5, 'high': 5}
ANSWER = 93
VARIANTS = [{'many': 20}, {'low': 2}, {'few': 10, 'high': 4}]


def solve(many=25, low=3, few=5, high=5):
    return len({low * i + high * j for i in range(many + 1) for j in range(few + 1)})


def check(many=25, low=3, few=5, high=5):
    reach = 1                                    # bit s is set when the score s is possible
    for mark in [low] * many + [high] * few:
        reach |= reach << mark
    return reach.bit_count()
