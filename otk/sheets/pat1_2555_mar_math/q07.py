"""ข้อ 7 — c = 6 and 2b²/a = 10, so a² − 5a − 36 = 0, a = 9, b² = 45: 5x² + 9y² = 405.

``focal`` = 12 and ``chord`` = 10. The answer is (a², b²). ``check`` uses the sum of the distances to the foci."""
import math

PARAMS = {'focal': 12, 'chord': 10}
ANSWER = (81, 45)
VARIANTS = [{'chord': 18}, {'focal': 8, 'chord': 12}, {'focal': 24, 'chord': 20}]


def solve(focal, chord):
    c, h = focal / 2, chord / 2
    a = (h + math.sqrt(h * h + 4 * c * c)) / 2
    return a * a, h * a


def check(focal, chord):
    # the end of the chord is chord/2 above one focus
    a = (chord / 2 + math.dist((focal / 2, chord / 2), (-focal / 2, 0))) / 2
    return a * a, a * a - focal * focal / 4
