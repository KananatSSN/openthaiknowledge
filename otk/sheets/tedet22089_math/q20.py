"""ข้อ 20 — C = 23° and HGC = 77°, so CHG = IHG = 80°.

``check`` uses the triangle cut off by GI; g is the angle IGB."""
PARAMS = {'g': 26}
ANSWER = 20
VARIANTS = [{'g': 30}]


def solve(g=26):
    hgc = (180 - g) / 2
    chg = 180 - 23 - hgc
    return 180 - 2 * chg


def check(g=26):
    # GI meets AC at an angle g − 23°, and the folded angle at I is again 23°
    outer = g - 23
    return 23 - outer

