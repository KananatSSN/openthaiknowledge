"""ข้อ 20 — AB = AC, E on AB and D on AC with ED ⊥ AC, BE = 22, CD = 30, ED = 12: AE − AD = 8 and AE² − AD² = 144 give AE = 13, AD = 5,
so AB = AC = 35, sin A = 12/13, [ABC] = 7350/13 and BCDE = 7350/13 − 30 = 6960/13 (written answer in this copy).

The answer is the area. ``solve`` uses the two equations and ½·AB·AC·sin A; ``check`` places the points in coordinates and uses the
shoelace formula.
"""

from fractions import Fraction

PARAMS = {"BE": 22, "CD": 30, "ED": 12}
ANSWER = 6960 / 13
VARIANTS = [{"BE": 20, "CD": 22}, {"BE": 10, "CD": 14, "ED": 6}, {"BE": 5, "CD": 6, "ED": 4}]
TOL = 1e-9


def solve(BE=22, CD=30, ED=12):
    diff = CD - BE                                # AE − AD
    s = Fraction(ED * ED, diff)                   # AE + AD
    AE, AD = (s + diff) / 2, (s - diff) / 2
    side = AE + BE
    sinA = Fraction(ED) / AE
    return float(side * side * sinA / 2 - AD * ED / 2)


def check(BE=22, CD=30, ED=12):
    for k in range(1, 400000):                    # AD in steps of 1/1000
        AD = k / 1000
        AE = AD + CD - BE
        if abs(AE * AE - AD * AD - ED * ED) < 1e-6:
            break
    else:
        return None
    side = AD + CD
    D, E = (AD, 0.0), (AD, float(ED))           # A at the origin, AC along the x-axis
    cosA, sinA = AD / AE, ED / AE
    C = (side, 0.0)
    B = (side * cosA, side * sinA)
    P = [B, C, D, E]
    return abs(sum(P[i][0] * P[(i + 1) % 4][1] - P[(i + 1) % 4][0] * P[i][1] for i in range(4))) / 2
