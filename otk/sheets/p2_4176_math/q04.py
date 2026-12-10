"""ข้อ 4 — the 4-m post is 70 cm taller than the 3 m 30 cm tree (option 1).

The answer is (the taller, heights in centimetres, the difference), or "เท่ากัน" when equal. ``check`` counts up from the smaller."""

PARAMS = {'na': 'เสาไฟ', 'a': 400, 'nb': 'ต้นไม้', 'b': 330}
ANSWER = ("เสาไฟ", 70)
VARIANTS = [{'b': 350}, {'a': 500}, {'a': 290, 'b': 330}]


def solve(na='เสาไฟ', a=400, nb='ต้นไม้', b=330):
    if a == b:
        return "เท่ากัน"
    return (na, a - b) if a > b else (nb, b - a)


def check(na='เสาไฟ', a=400, nb='ต้นไม้', b=330):
    lo, hi = sorted((a, b))
    k = 0
    while lo + k < hi:
        k += 1
    return "เท่ากัน" if k == 0 else (na if a == hi else nb, k)
