"""ข้อ 30 — BD = 4, and BAD = ACD makes BAC a right angle, so AB² = BD · BC and BC = 25/4 = 6.25.

``check`` uses the tangent of the equal angles."""
import math

PARAMS = {'ab': 5, 'ad': 3}
ANSWER = 6.25
VARIANTS = [{'ab': 13, 'ad': 12}, {'ab': 10, 'ad': 6}]


def solve(ab=5, ad=3):
    return ab * ab / math.sqrt(ab * ab - ad * ad)


def check(ab=5, ad=3):
    angle = math.acos(ad / ab)
    return ad * math.tan(angle) + ad / math.tan(angle)
