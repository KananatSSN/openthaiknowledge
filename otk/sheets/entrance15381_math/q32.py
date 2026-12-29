"""ข้อ 32 — b = 98 + 14 = 112 and the total 9 · 106 = 954 makes a = 109, the fifth number.

``check`` tries every whole a between its neighbours."""
PARAMS = {'mean9': 954, 'range': 14}
ANSWER = 109
VARIANTS = [{'mean9': 950}, {'mean9': 952, 'range': 15}]
_KNOWN = (98, 100, 101, 104, 109, 110, 111)


def solve(mean9=954, range=14):
    return mean9 - sum(_KNOWN) - 98 - range


def check(mean9=954, range=14):
    a = 104
    while a <= 109:
        data = sorted((*_KNOWN, a, _KNOWN[0] + range))
        if sum(data) == mean9:
            return data[4]
        a += 1
