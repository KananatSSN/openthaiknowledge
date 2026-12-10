"""ข้อ 10 — 5,340, 5,390, 5,440, 5,490 counts up by 50 (option 4).

The answer is the constant step, negative when the terms count down. ``check`` tries steps from −1000 to 1000."""

PARAMS = {'seq': [5340, 5390, 5440, 5490]}
ANSWER = 50
VARIANTS = [{'seq': [5340, 5345, 5350, 5355]}, {'seq': [5490, 5440, 5390, 5340]}, {'seq': [12, 112, 212, 312]}]


def solve(seq=[5340, 5390, 5440, 5490]):
    d = seq[1] - seq[0]
    return d if all(seq[i + 1] - seq[i] == d for i in range(len(seq) - 1)) else None


def check(seq=[5340, 5390, 5440, 5490]):
    for d in range(-1000, 1001):
        if all(seq[0] + i * d == x for i, x in enumerate(seq)):
            return d
    return None
