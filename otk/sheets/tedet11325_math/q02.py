"""ข้อ 2 — a = 105 and b = 360 − 85 − 70 − 105.

``check`` tries the angles; w is the 85°."""
PARAMS = {'w': 85}
ANSWER = 100
VARIANTS = [{'w': 95}]


def solve(w=85):
    a = 180 - 32 - 43
    return 360 - w - 70 - a


def check(w=85):
    for a in range(1, 180):
        if 32 + a + 43 == 180:
            return next(b for b in range(1, 360) if a + w + b + 70 == 360)
    return None

