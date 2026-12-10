"""ข้อ 10 — the first box (35 cm) is 10 cm taller than the second (25 cm) (option 2).

The answer is (the taller, the difference), or "เท่ากัน" when equal. ``check`` counts up from the smaller."""

PARAMS = {'na': 'กล่องใบแรก', 'a': 35, 'nb': 'กล่องใบที่สอง', 'b': 25}
ANSWER = ("กล่องใบแรก", 10)
VARIANTS = [{'b': 31}, {'a': 20}, {'a': 40, 'b': 40}]


def solve(na='กล่องใบแรก', a=35, nb='กล่องใบที่สอง', b=25):
    if a == b:
        return "เท่ากัน"
    return (na, a - b) if a > b else (nb, b - a)


def check(na='กล่องใบแรก', a=35, nb='กล่องใบที่สอง', b=25):
    lo, hi = sorted((a, b))
    k = 0
    while lo + k < hi:
        k += 1
    return "เท่ากัน" if k == 0 else (na if a == hi else nb, k)
