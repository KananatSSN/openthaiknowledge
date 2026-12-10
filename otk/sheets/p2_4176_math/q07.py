"""ข้อ 7 — the 20-cm rope is 4 cm longer than the 16-cm straw (option 1).

The answer is (the longer, the difference), or "เท่ากัน" when equal. ``check`` counts up from the smaller."""

PARAMS = {'na': 'หลอด', 'a': 16, 'nb': 'เชือก', 'b': 20}
ANSWER = ("เชือก", 4)
VARIANTS = [{'a': 18}, {'b': 25}, {'a': 30, 'b': 30}]


def solve(na='หลอด', a=16, nb='เชือก', b=20):
    if a == b:
        return "เท่ากัน"
    return (na, a - b) if a > b else (nb, b - a)


def check(na='หลอด', a=16, nb='เชือก', b=20):
    lo, hi = sorted((a, b))
    k = 0
    while lo + k < hi:
        k += 1
    return "เท่ากัน" if k == 0 else (na if a == hi else nb, k)
