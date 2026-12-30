"""ข้อ 17 — The first door keeps 1/3, so the other closed door has 2/3.

``check`` lists the cases with their weights; doors is the number of doors, of which the host opens all but one other."""
from fractions import Fraction

PARAMS = {'doors': 3}
ANSWER = 2 / 3
VARIANTS = [{'doors': 4}]


def solve(doors=3):
    return (doors - 1) / doors


def check(doors=3):
    # weight of "the host leaves door d closed" for each place of the prize; the player holds door 1
    left = Fraction(0)
    win = Fraction(0)
    for prize in range(1, doors + 1):
        for closed in range(2, doors + 1):
            if prize == 1:
                w = Fraction(1, doors) * Fraction(1, doors - 1)
            else:
                w = Fraction(1, doors) if closed == prize else Fraction(0)
            if closed == doors:
                left += w
                win += w if prize == closed else 0
    return float(win / left)
