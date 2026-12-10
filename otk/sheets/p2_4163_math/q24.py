"""ข้อ 24 — Friday 8 and Wednesday 5 pictures at 10 cakes: 30 more on Friday.

The pictograph is {day: pictures}, each picture `per` cakes. The answer is the cakes of a minus the cakes of b. ``check`` counts cakes picture by picture."""

PARAMS = {'pics': {'จันทร์': 5, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 8}, 'per': 10, 'a': 'ศุกร์', 'b': 'พุธ'}
ANSWER = 30
VARIANTS = [{'per': 5}, {'b': 'อังคาร'}, {'a': 'พฤหัสบดี', 'b': 'จันทร์', 'per': 4}]


def solve(pics={'จันทร์': 5, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 8}, per=10, a='ศุกร์', b='พุธ'):
    return (pics[a] - pics[b]) * per


def check(pics={'จันทร์': 5, 'อังคาร': 4, 'พุธ': 5, 'พฤหัสบดี': 6, 'ศุกร์': 8}, per=10, a='ศุกร์', b='พุธ'):
    return sum(per for _ in range(pics[a])) - sum(per for _ in range(pics[b]))
