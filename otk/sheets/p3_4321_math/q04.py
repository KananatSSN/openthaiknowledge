"""ข้อ 4 — 3,564, 3,560, 3,556, 3,552 counts down by 4 (option 4).

The answer is the constant step, negative when the terms count down. ``check`` tries steps from −1000 to 1000."""

PARAMS = {'seq': [3564, 3560, 3556, 3552]}
ANSWER = -4
VARIANTS = [{'seq': [3564, 3561, 3558, 3555]}, {'seq': [3552, 3556, 3560, 3564]}, {'seq': [900, 891, 882, 873]}]


def solve(seq=[3564, 3560, 3556, 3552]):
    d = seq[1] - seq[0]
    return d if all(seq[i + 1] - seq[i] == d for i in range(len(seq) - 1)) else None


def check(seq=[3564, 3560, 3556, 3552]):
    for d in range(-1000, 1001):
        if all(seq[0] + i * d == x for i, x in enumerate(seq)):
            return d
    return None
