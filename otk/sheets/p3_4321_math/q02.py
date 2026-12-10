"""ข้อ 2 — 175, 200, 225, 250, 275 goes up by 25 (option 2).

The answer is the constant step, negative when the terms count down. ``check`` tries steps from −1000 to 1000."""

PARAMS = {'seq': [175, 200, 225, 250, 275]}
ANSWER = 25
VARIANTS = [{'seq': [175, 225, 275, 325, 375]}, {'seq': [60, 75, 90, 105, 120]}, {'seq': [300, 295, 290, 285, 280]}]


def solve(seq=[175, 200, 225, 250, 275]):
    d = seq[1] - seq[0]
    return d if all(seq[i + 1] - seq[i] == d for i in range(len(seq) - 1)) else None


def check(seq=[175, 200, 225, 250, 275]):
    for d in range(-1000, 1001):
        if all(seq[0] + i * d == x for i, x in enumerate(seq)):
            return d
    return None
