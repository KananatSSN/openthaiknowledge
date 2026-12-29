"""ข้อ 2 — 180 do not like ลูกทุ่ง: 70 + 80 + 30, so 15 like all three and 120 − 50 − 30 − 15 = 25.

``check`` tries every way to fill the diagram."""
PARAMS = {'n': 300}
ANSWER = 25
VARIANTS = [{'n': 295}]


def solve(n=300):
    krung_thai = n - 120 - 70 - 80
    return 120 - 50 - 30 - (45 - krung_thai)


def check(n=300):
    r = {x for x in range(121) for all3 in range(46) if 50 + 30 + x + all3 == 120 and 50 + 70 + 80 + 30 + x + 45 == n}
    return r.pop() if len(r) == 1 else None
