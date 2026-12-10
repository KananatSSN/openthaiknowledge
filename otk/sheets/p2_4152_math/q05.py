"""ข้อ 5 — on the scale the giraffe reaches 6 and the tree 8, so the tree is taller by 2 (the giraffe is 2 cm shorter) (option 1).

The answer is (the taller, the difference), or "เท่ากัน" when equal. ``check`` counts up from the shorter."""

PARAMS = {'na': 'ยีราฟ', 'a': 6, 'nb': 'ต้นไม้', 'b': 8}
ANSWER = ("ต้นไม้", 2)
VARIANTS = [{'b': 9}, {'a': 8}, {'a': 7, 'b': 4}]


def solve(na='ยีราฟ', a=6, nb='ต้นไม้', b=8):
    if a == b:
        return "เท่ากัน"
    return (na, a - b) if a > b else (nb, b - a)


def check(na='ยีราฟ', a=6, nb='ต้นไม้', b=8):
    lo, hi = sorted((a, b))
    k = 0
    while lo + k < hi:
        k += 1
    return "เท่ากัน" if k == 0 else (na if a == hi else nb, k)
