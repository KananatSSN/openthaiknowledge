"""ข้อ 9 — 5,843, 5,818, 5,793, 5,768 counts down by 25 (option 2).

The answer is the constant step, negative when the terms count down. ``check`` tries steps from −1000 to 1000."""

PARAMS = {'seq': [5843, 5818, 5793, 5768]}
ANSWER = -25
VARIANTS = [{'seq': [5843, 5838, 5833, 5828]}, {'seq': [5768, 5793, 5818, 5843]}, {'seq': [100, 50, 0, -50]}]


def solve(seq=[5843, 5818, 5793, 5768]):
    d = seq[1] - seq[0]
    return d if all(seq[i + 1] - seq[i] == d for i in range(len(seq) - 1)) else None


def check(seq=[5843, 5818, 5793, 5768]):
    for d in range(-1000, 1001):
        if all(seq[0] + i * d == x for i, x in enumerate(seq)):
            return d
    return None
