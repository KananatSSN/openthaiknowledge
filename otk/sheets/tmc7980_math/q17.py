"""ข้อ 17 — BC : DE = 120 : 90 = 4 : 3, so ADE is 9/16 of ABC, and 7/16 of ABC is 120 + 90: 480.

``check`` uses coordinates; e is the 90."""
PARAMS = {'e': 90}
ANSWER = 480
VARIANTS = [{'e': 60}]


def solve(e=90):
    k = e / 120
    return round((120 + e) / (1 - k * k), 9)


def check(e=90):
    # A = (0, 0), B = (b, 0), C = (0, 2): area b; D = (kb, 0), E = (0, 2k)
    lo, hi = 0.0, 1.0
    for _ in range(200):
        k = (lo + hi) / 2
        # areas for b = 1: BCD = 1 − k, CED = k(1 − k)
        lo, hi = (k, hi) if k * (1 - k) / (1 - k) < e / 120 else (lo, k)
    return round(120 / (1 - lo), 6)
