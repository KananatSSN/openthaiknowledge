"""ข้อ 50 — CB = ED = 24 and ∠ACB = 30°, so AB = 24·tan 30° = 8√3.

``check`` uses the 30–60–90 triangle: the hypotenuse is twice AB."""
import math

PARAMS = {'ed': 24}
ANSWER = 8 * math.sqrt(3)
VARIANTS = [{'ed': 12}, {'ed': 30}, {'ed': 5}]


def solve(ed=24):
    return ed * math.tan(math.radians(30))


def check(ed=24):
    return math.sqrt(ed * ed / 3)                # (2h)² = h² + ed²
