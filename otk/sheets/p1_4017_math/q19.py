"""ข้อ 19 — the 40-cm rope is 23 cm longer than the 17-cm straw (option 3).

The answer is (the longer, the difference), or "เท่ากัน" when equal. ``check`` counts up from the shorter."""

PARAMS = {'na': 'หลอด', 'a': 17, 'nb': 'เชือก', 'b': 40}
ANSWER = ("เชือก", 23)
VARIANTS = [{'a': 25}, {'b': 30}, {'a': 33, 'b': 33}]


def solve(na='หลอด', a=17, nb='เชือก', b=40):
    if a == b:
        return 'เท่ากัน'
    return (na, a - b) if a > b else (nb, b - a)


def check(na='หลอด', a=17, nb='เชือก', b=40):
    lo, hi = sorted((a, b))
    k = 0
    while lo + k < hi:
        k += 1
    return 'เท่ากัน' if k == 0 else (na if a == hi else nb, k)
