"""ข้อ 1.23 — 4 hours turn the hour hand 4 × 30° = 120°.

The answer is the angle. ``check`` follows the hand minute by minute."""

PARAMS = {'start': 19, 'end': 23}
ANSWER = 120
VARIANTS = [{'end': 22}, {'start': 18}, {'start': 13, 'end': 14}]


def solve(start=19, end=23):
    return 30 * (end - start)


def check(start=19, end=23):
    a = 0.0
    for _ in range((end - start) * 60):
        a += 0.5
    return int(round(a))
