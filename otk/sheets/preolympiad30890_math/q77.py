"""ข้อ 77 — AB = 20, so r = (21 + 20 − 29)/2 = 6 and the circumference is 12π.

``check`` uses r = area ÷ half the perimeter."""
import math

PARAMS = {'ac': 21, 'bc': 29}
ANSWER = 12 * math.pi
VARIANTS = [{'ac': 8, 'bc': 17}, {'ac': 12, 'bc': 13}, {'ac': 24, 'bc': 25}]


def solve(ac=21, bc=29):
    ab = math.sqrt(bc * bc - ac * ac)
    return math.pi * (ac + ab - bc)


def check(ac=21, bc=29):
    ab = math.sqrt((bc - ac) * (bc + ac))
    return 2 * math.pi * (ac * ab / 2) / ((ab + ac + bc) / 2)
