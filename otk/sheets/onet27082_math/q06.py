"""ข้อ 6 — Every price from 5 to 19 August (at most 35.8) lies below every price from 2 to 16 September (at least 36.0). The others fail: prices fall after 5 August, stay below 35.85 in the middle of August, and reach 36.8 again before 2 September. The answer is the option number.

``check`` compares the ranges read from the graph; low is the lowest price from 2 to 16 September."""
PARAMS = {'low': 36.0}
ANSWER = 3
VARIANTS = [{'low': 35.5}]


def solve(low=36.0):
    ok = (35.15 >= 35.8, 35.15 > 35.85, low > 35.8, 36.8 < 35.85)
    return ok.index(True) + 1 if True in ok else 'ไม่มี'


def check(low=36.0):
    july, aug, late, sept = (35.85, 36.65, 36.75), (35.8, 35.15, 35.7), (35.7, 36.8), (low, 36.65, 36.95)
    good = []
    if min(aug + late) >= aug[0]:
        good.append(1)
    if all(p > july[0] for p in aug[1:]):
        good.append(2)
    if all(b > a for a in aug for b in sept):
        good.append(3)
    if all(b < a for a in july for b in late):
        good.append(4)
    return good[0] if good else 'ไม่มี'

