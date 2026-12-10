"""ข้อ 1.25 — doubling all three dimensions multiplies the volume by 8: it rises by 700% (800% of the original).

The answer is the percentage increase. ``k`` is the scale factor. ``check`` computes both volumes."""

PARAMS = {'k': 2}
ANSWER = 700
VARIANTS = [{'k': 3}, {'k': 1}, {'k': 4}]
NOTE = "'เพิ่มขึ้น … กี่เปอร์เซ็นต์' is read as the increase (700%); 800% of the original is choice 4."


def solve(k=2):
    return 100 * (k ** 3 - 1)


def check(k=2):
    w, ln, h = 3, 5, 7
    v1 = w * ln * h / 3
    v2 = (k * w) * (k * ln) * (k * h) / 3
    return int(round(100 * (v2 - v1) / v1))
