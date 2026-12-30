"""ข้อ 14 — Nine steps of 13/3.

``check`` fills the ten boxes; f is the −5."""
from fractions import Fraction

PARAMS = {'f': -5}
ANSWER = 39
VARIANTS = [{'f': -4}]


def solve(f=-5):
    return 9 * (Fraction(-2, 3) - f)


def check(f=-5):
    step = Fraction(-2, 3) - f
    box = [f]
    for _ in range(3):
        box.insert(0, box[0] - step)
    while len(box) < 10:
        box.append(box[-1] + step)
    return box[-1] - box[0]

