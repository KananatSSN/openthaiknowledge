"""ข้อ 13 — 8,017, 8,020, 8,023, 8,026 counts up by 3 (option 3).

The answer is the constant step, negative when the terms count down. ``check`` tries steps from −1000 to 1000."""

PARAMS = {'seq': [8017, 8020, 8023, 8026]}
ANSWER = 3
VARIANTS = [{'seq': [8017, 8021, 8025, 8029]}, {'seq': [8026, 8023, 8020, 8017]}, {'seq': [5, 12, 19, 26]}]


def solve(seq=[8017, 8020, 8023, 8026]):
    d = seq[1] - seq[0]
    return d if all(seq[i + 1] - seq[i] == d for i in range(len(seq) - 1)) else None


def check(seq=[8017, 8020, 8023, 8026]):
    for d in range(-1000, 1001):
        if all(seq[0] + i * d == x for i, x in enumerate(seq)):
            return d
    return None
