"""ข้อ 14 — แอม 156 cm is 12 cm shorter than โอ๋ 168 cm (option 3).

The answer is (the taller, the difference), or "เท่ากัน" when equal. ``check`` counts up from the shorter."""

PARAMS = {'na': 'แอม', 'a': 156, 'nb': 'โอ๋', 'b': 168}
ANSWER = ("โอ๋", 12)
VARIANTS = [{'b': 160}, {'a': 170}, {'a': 140, 'b': 140}]


def solve(na='แอม', a=156, nb='โอ๋', b=168):
    if a == b:
        return 'เท่ากัน'
    return (na, a - b) if a > b else (nb, b - a)


def check(na='แอม', a=156, nb='โอ๋', b=168):
    lo, hi = sorted((a, b))
    k = 0
    while lo + k < hi:
        k += 1
    return 'เท่ากัน' if k == 0 else (na if a == hi else nb, k)
