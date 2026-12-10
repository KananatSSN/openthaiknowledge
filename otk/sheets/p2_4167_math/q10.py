"""ข้อ 10 — the 7-cm pencil is 4 cm longer than the 3-cm eraser (option 3).

The answer is (the longer, the difference), or "เท่ากัน" when equal. ``check`` counts up from the smaller."""

PARAMS = {'na': 'ดินสอ', 'a': 7, 'nb': 'ยางลบ', 'b': 3}
ANSWER = ("ดินสอ", 4)
VARIANTS = [{'b': 5}, {'a': 2}, {'a': 6, 'b': 6}]


def solve(na='ดินสอ', a=7, nb='ยางลบ', b=3):
    if a == b:
        return "เท่ากัน"
    return (na, a - b) if a > b else (nb, b - a)


def check(na='ดินสอ', a=7, nb='ยางลบ', b=3):
    lo, hi = sorted((a, b))
    k = 0
    while lo + k < hi:
        k += 1
    return "เท่ากัน" if k == 0 else (na if a == hi else nb, k)
