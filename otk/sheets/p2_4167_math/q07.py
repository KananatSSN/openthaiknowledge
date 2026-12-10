"""ข้อ 7 — แจน 127 cm is 8 cm taller than จั่น 119 cm (option 3).

The answer is (the taller, the difference), or "เท่ากัน" when equal. ``check`` counts up from the smaller."""

PARAMS = {'na': 'แจน', 'a': 127, 'nb': 'จั่น', 'b': 119}
ANSWER = ("แจน", 8)
VARIANTS = [{'b': 125}, {'a': 110}, {'a': 98, 'b': 98}]


def solve(na='แจน', a=127, nb='จั่น', b=119):
    if a == b:
        return "เท่ากัน"
    return (na, a - b) if a > b else (nb, b - a)


def check(na='แจน', a=127, nb='จั่น', b=119):
    lo, hi = sorted((a, b))
    k = 0
    while lo + k < hi:
        k += 1
    return "เท่ากัน" if k == 0 else (na if a == hi else nb, k)
