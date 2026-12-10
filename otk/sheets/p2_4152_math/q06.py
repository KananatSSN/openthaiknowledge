"""ข้อ 6 — the dog (50 cm) is 20 cm taller than the chicken (30 cm) (option 1).

The answer is (the taller, the difference), or "เท่ากัน" when equal. ``check`` counts up from the shorter."""

PARAMS = {'na': 'ไก่', 'a': 30, 'nb': 'สุนัข', 'b': 50}
ANSWER = ("สุนัข", 20)
VARIANTS = [{'b': 45}, {'a': 50}, {'a': 62, 'b': 48}]


def solve(na='ไก่', a=30, nb='สุนัข', b=50):
    if a == b:
        return "เท่ากัน"
    return (na, a - b) if a > b else (nb, b - a)


def check(na='ไก่', a=30, nb='สุนัข', b=50):
    lo, hi = sorted((a, b))
    k = 0
    while lo + k < hi:
        k += 1
    return "เท่ากัน" if k == 0 else (na if a == hi else nb, k)
