"""ข้อ 54 — AC = 2AB, so AB = 2, AC = 4 and BC = 2√3.

AB + AC = s. ``check`` bisects on AB with Pythagoras and the 60° angle."""
import math

PARAMS = {'s': 6}
ANSWER = 2 * math.sqrt(3)
VARIANTS = [{'s': 9}, {'s': 12}, {'s': 5}]


def solve(s=6):
    return s / 3 * math.sqrt(3)


def check(s=6):
    lo, hi = 0.0, s / 2
    for _ in range(100):
        ab = (lo + hi) / 2
        bc = math.sqrt((s - ab) ** 2 - ab * ab)
        lo, hi = (ab, hi) if math.degrees(math.atan2(bc, ab)) > 60 else (lo, ab)
    return bc
