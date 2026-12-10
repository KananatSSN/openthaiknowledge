"""ข้อ 22 — item 21's pattern counts up by 25.

The answer is the constant step, negative when the terms count down. ``check`` tries steps from −1000 to 1000."""

PARAMS = {'seq': [125, 150, 175, 200, 225, 250, 275, 300]}
ANSWER = 25
VARIANTS = [{'seq': [125, 175, 225, 275, 325]}, {'seq': [900, 890, 880, 870]}, {'seq': [7, 14, 21, 28]}]


def solve(seq=[125, 150, 175, 200, 225, 250, 275, 300]):
    d = seq[1] - seq[0]
    return d if all(seq[i + 1] - seq[i] == d for i in range(len(seq) - 1)) else None


def check(seq=[125, 150, 175, 200, 225, 250, 275, 300]):
    for d in range(-1000, 1001):
        if all(seq[0] + i * d == x for i, x in enumerate(seq)):
            return d
    return None
