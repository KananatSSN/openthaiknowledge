"""ข้อ 13 — the black bucket (30 l) holds 15 litres more than the white (15 l) (option 2).

The answer is (the larger, the difference), or "เท่ากัน" when equal. ``check`` counts up from the smaller."""

PARAMS = {'na': 'ถังสีดำ', 'a': 30, 'nb': 'ถังสีขาว', 'b': 15}
ANSWER = ("ถังสีดำ", 15)
VARIANTS = [{'b': 25}, {'a': 12}, {'a': 20, 'b': 20}]


def solve(na='ถังสีดำ', a=30, nb='ถังสีขาว', b=15):
    if a == b:
        return "เท่ากัน"
    return (na, a - b) if a > b else (nb, b - a)


def check(na='ถังสีดำ', a=30, nb='ถังสีขาว', b=15):
    lo, hi = sorted((a, b))
    k = 0
    while lo + k < hi:
        k += 1
    return "เท่ากัน" if k == 0 else (na if a == hi else nb, k)
