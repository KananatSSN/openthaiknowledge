"""ข้อ 5 — in 56,309 the 0 is in the tens place and is worth 0 (option 2).

The answer is (place, value) of the digit d. ``solve`` reads the digit string from the right; ``check`` peels digits off with divmod."""

PARAMS = {'n': 56309, 'd': 0, 'names': {0: 'หน่วย', 1: 'สิบ', 2: 'ร้อย', 3: 'พัน', 4: 'หมื่น', 5: 'แสน'}}
ANSWER = ("สิบ", 0)
VARIANTS = [{'n': 56039}, {'n': 50369}, {'n': 47215, 'd': 7}]


def solve(n=56309, d=0, names={0: 'หน่วย', 1: 'สิบ', 2: 'ร้อย', 3: 'พัน', 4: 'หมื่น', 5: 'แสน'}):
    s = str(n)[::-1]
    k = s.index(str(d))
    assert s.count(str(d)) == 1
    return (names[k], d * 10 ** k)


def check(n=56309, d=0, names={0: 'หน่วย', 1: 'สิบ', 2: 'ร้อย', 3: 'พัน', 4: 'หมื่น', 5: 'แสน'}):
    hits = []
    k, x = 0, n
    while x:
        x, r = divmod(x, 10)
        if r == d:
            hits.append((names[k], r * 10 ** k))
        k += 1
    return hits[0] if len(hits) == 1 else None
