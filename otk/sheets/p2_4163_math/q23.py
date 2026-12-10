"""ข้อ 23 — Monday 5 and Tuesday 4 pictures at 10 cakes: Tuesday sold 10 fewer.

The pictograph is {day: pictures}, each picture `per` cakes. The answer is the cakes of a minus the cakes of b. ``check`` counts cakes picture by picture."""

PARAMS = {'pics': {'จันทร์': 5, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 8}, 'per': 10, 'a': 'จันทร์', 'b': 'อังคาร'}
ANSWER = 10
VARIANTS = [{'per': 5}, {'a': 'ศุกร์'}, {'a': 'พฤหัสบดี', 'b': 'อังคาร', 'per': 3}]


def solve(pics={'จันทร์': 5, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 8}, per=10, a='จันทร์', b='อังคาร'):
    return (pics[a] - pics[b]) * per


def check(pics={'จันทร์': 5, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 8}, per=10, a='จันทร์', b='อังคาร'):
    return sum(per for _ in range(pics[a])) - sum(per for _ in range(pics[b]))
