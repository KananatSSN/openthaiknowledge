"""ข้อ 22 — 50 cakes is 5 pictures: Monday and Wednesday.

The pictograph is {day: pictures}, each picture `per` cakes. The answer is the tuple of days with exactly `target` cakes, in chart order. ``check`` counts cakes picture by picture."""

PARAMS = {'pics': {'จันทร์': 5, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 8}, 'per': 10, 'target': 50}
ANSWER = ("จันทร์", "พุธ")
VARIANTS = [{'target': 60}, {'per': 5, 'target': 20}, {'target': 80}]


def solve(pics={'จันทร์': 5, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 8}, per=10, target=50):
    return tuple(d for d, v in pics.items() if v * per == target)


def check(pics={'จันทร์': 5, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 8}, per=10, target=50):
    out = ()
    for d, v in pics.items():
        if sum(per for _ in range(v)) == target:
            out += (d,)
    return out
