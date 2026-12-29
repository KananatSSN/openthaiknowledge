"""ข้อ 73 — AC = 4, AB = √41, and the ratio 15 : 5 makes AD = 3√41.

``check`` finds AE and uses Pythagoras in the big triangle."""
import math

PARAMS = {'bc': 5, 'de': 15, 'area': 10}
ANSWER = 3 * math.sqrt(41)
VARIANTS = [{'de': 10}, {'bc': 3, 'de': 12, 'area': 6}, {'bc': 4, 'de': 6, 'area': 14}]


def solve(bc=5, de=15, area=10):
    return de / bc * math.hypot(bc, 2 * area / bc)


def check(bc=5, de=15, area=10):
    big_area = area * (de / bc) ** 2
    return math.sqrt(de ** 2 + (2 * big_area / de) ** 2)
