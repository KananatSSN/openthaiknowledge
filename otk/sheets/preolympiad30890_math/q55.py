"""ข้อ 55 — Half the base over the height is √3, so half the apex angle is 60° and the apex is 120°.

No option fits; 60° is the half angle. Height ``h`` and base ``k``√3. ``check`` uses the cosine rule."""
import math

PARAMS = {'h': 2, 'k': 4}
ANSWER = 120
VARIANTS = [{'h': 6}, {'h': 3, 'k': 2}, {'k': 7}]


def solve(h=2, k=4):
    return 2 * math.degrees(math.atan2(k * math.sqrt(3) / 2, h))


def check(h=2, k=4):
    base2 = 3 * k * k
    side2 = h * h + base2 / 4
    return math.degrees(math.acos((2 * side2 - base2) / (2 * side2)))
