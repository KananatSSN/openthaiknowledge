"""ข้อ 1.19 — BC = 6; △ADE (right angle at D, angle A shared) is similar to △ABC with DE ↔ BC, so the area ratio is (6/2)² = 9.

The answer is [ABC]/[ADE]. ``check`` uses tan A to find AD."""

PARAMS = {'ab': 8, 'ac': 10, 'de': 2}
ANSWER = 9
VARIANTS = [{'de': 3}, {'ab': 12, 'ac': 13}, {'ab': 4, 'ac': 5, 'de': 1}]
TOL = 1e-9


def solve(ab=8, ac=10, de=2):
    import math
    bc = math.sqrt(ac * ac - ab * ab)
    v = (bc / de) ** 2
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v


def check(ab=8, ac=10, de=2):
    import math
    bc = math.sqrt(ac * ac - ab * ab)
    ad = de / (bc / ab)
    v = (ab * bc / 2) / (ad * de / 2)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
