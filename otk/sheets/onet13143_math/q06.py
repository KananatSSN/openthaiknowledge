"""ข้อ 6 — In July the price stays above that of 1 July; in May and August it also falls below the first day. The answer is the option number.

``check`` compares with the ranges read from the graph; low is the lowest price later in July."""
PARAMS = {'low': 35.5}
ANSWER = 3
VARIANTS = [{'low': 35.0}]


def solve(low=35.5):
    ok = (35.2 > 36.2, 34.1 > 34.4, low > 35.3, 36.8 < 35.3)
    return ok.index(True) + 1 if True in ok else 'ไม่มี'


def check(low=35.5):
    months = (36.2, (35.2, 36.4)), (34.4, (34.1, 34.8)), (35.3, (low, 36.8))
    good = [k for k, (buy, sell) in enumerate(months, 1) if all(s > buy for s in sell)]
    if all(s < 35.3 for s in (low, 36.8)):
        good.append(4)
    return good[0] if good else 'ไม่มี'

