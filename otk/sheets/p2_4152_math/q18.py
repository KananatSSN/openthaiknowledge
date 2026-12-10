"""ข้อ 18 — Tuesday 7 and Wednesday 4 pictures: 30 more cakes on Tuesday (option 3).

The pictograph is {day: pictures}, each picture `per` cakes. The answer is the cakes on the first day minus the second. ``check`` counts cakes picture by picture."""

PARAMS = {'days': {'จันทร์': 3, 'อังคาร': 7, 'พุธ': 4, 'พฤหัสบดี': 5, 'ศุกร์': 2, 'เสาร์': 3, 'อาทิตย์': 5}, 'per': 10, 'ds': ['อังคาร', 'พุธ']}
ANSWER = 30
VARIANTS = [{'ds': ['อังคาร', 'ศุกร์']}, {'per': 5}, {'ds': ['พฤหัสบดี', 'จันทร์'], 'per': 4}]


def solve(days={'จันทร์': 3, 'อังคาร': 7, 'พุธ': 4, 'พฤหัสบดี': 5, 'ศุกร์': 2, 'เสาร์': 3, 'อาทิตย์': 5}, per=10, ds=['อังคาร', 'พุธ']):
    a, b = (days[d] * per for d in ds)
    return a - b


def check(days={'จันทร์': 3, 'อังคาร': 7, 'พุธ': 4, 'พฤหัสบดี': 5, 'ศุกร์': 2, 'เสาร์': 3, 'อาทิตย์': 5}, per=10, ds=['อังคาร', 'พุธ']):
    a, b = (sum(per for _ in range(days[d])) for d in ds)
    return a - b
