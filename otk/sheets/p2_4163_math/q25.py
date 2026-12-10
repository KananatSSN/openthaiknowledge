"""ข้อ 25 — 5 + 4 + 5 + 6 + 8 = 28 pictures at 10 cakes: 280 cakes in the week.

The pictograph is {day: pictures}, each picture `per` cakes. The answer is the week's total. ``check`` counts cakes picture by picture."""

PARAMS = {'pics': {'จันทร์': 5, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 8}, 'per': 10}
ANSWER = 280
VARIANTS = [{'per': 5}, {'pics': {'จันทร์': 5, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 10}}, {'pics': {'จันทร์': 1, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 8}, 'per': 3}]


def solve(pics={'จันทร์': 5, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 8}, per=10):
    return sum(pics.values()) * per


def check(pics={'จันทร์': 5, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 8}, per=10):
    t = 0
    for v in pics.values():
        for _ in range(v):
            t += per
    return t
