"""ข้อ 23 — 2 chickens and 3 pigs have 5 heads and 2 × 2 + 3 × 4 = 16 legs: 21 in all.

The answer is heads + legs. ``check`` counts animal by animal."""

PARAMS = {'chickens': 2, 'pigs': 3}
ANSWER = 21
VARIANTS = [{'chickens': 4}, {'pigs': 5}, {'chickens': 0, 'pigs': 2}]


def solve(chickens=2, pigs=3):
    return (chickens + pigs) + 2 * chickens + 4 * pigs


def check(chickens=2, pigs=3):
    t = 0
    for _ in range(chickens):
        t += 1 + 2
    for _ in range(pigs):
        t += 1 + 4
    return t
