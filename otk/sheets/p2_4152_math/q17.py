"""ข้อ 17 — Monday 3 and Wednesday 4 pictures: 70 cakes (option 1).

The pictograph is {day: pictures}, each picture `per` cakes. The answer is the cakes on the two days together. ``check`` counts cakes picture by picture."""

PARAMS = {'days': {'จันทร์': 3, 'อังคาร': 7, 'พุธ': 4, 'พฤหัสบดี': 5, 'ศุกร์': 2, 'เสาร์': 3, 'อาทิตย์': 5}, 'per': 10, 'ds': ['จันทร์', 'พุธ']}
ANSWER = 70
VARIANTS = [{'ds': ['อังคาร', 'พุธ']}, {'per': 5}, {'ds': ['ศุกร์', 'เสาร์'], 'per': 4}]


def solve(days={'จันทร์': 3, 'อังคาร': 7, 'พุธ': 4, 'พฤหัสบดี': 5, 'ศุกร์': 2, 'เสาร์': 3, 'อาทิตย์': 5}, per=10, ds=['จันทร์', 'พุธ']):
    a, b = (days[d] * per for d in ds)
    return a + b


def check(days={'จันทร์': 3, 'อังคาร': 7, 'พุธ': 4, 'พฤหัสบดี': 5, 'ศุกร์': 2, 'เสาร์': 3, 'อาทิตย์': 5}, per=10, ds=['จันทร์', 'พุธ']):
    a, b = (sum(per for _ in range(days[d])) for d in ds)
    return a + b
