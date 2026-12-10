"""ข้อ 10 — both are 175 cm, so they are the same height (option 1).

The answer is (the taller, the difference), or "เท่ากัน" when equal. ``check`` counts up from the shorter."""

PARAMS = {'na': 'พี่นุ่น', 'a': 175, 'nb': 'หนุ่ม', 'b': 175}
ANSWER = "เท่ากัน"
VARIANTS = [{'b': 165}, {'a': 160}, {'a': 98, 'b': 120}]


def solve(na='พี่นุ่น', a=175, nb='หนุ่ม', b=175):
    if a == b:
        return "เท่ากัน"
    return (na, a - b) if a > b else (nb, b - a)


def check(na='พี่นุ่น', a=175, nb='หนุ่ม', b=175):
    lo, hi = sorted((a, b))
    k = 0
    while lo + k < hi:
        k += 1
    return "เท่ากัน" if k == 0 else (na if a == hi else nb, k)
