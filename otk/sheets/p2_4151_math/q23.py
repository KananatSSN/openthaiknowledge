"""ข้อ 23 — blue 5 and red 3 pictures at 5 cars: 10 more blue cars.

The pictograph is {colour: pictures}, each picture `per` cars. The answer is the cars of a minus the cars of b. ``check`` counts cars picture by picture."""

PARAMS = {'pics': {'แดง': 3, 'ขาว': 7, 'น้ำเงิน': 5, 'ดำ': 4}, 'per': 5, 'a': 'น้ำเงิน', 'b': 'แดง'}
ANSWER = 10
VARIANTS = [{'per': 4}, {'b': 'ดำ'}, {'a': 'ขาว', 'b': 'แดง', 'per': 3}]


def solve(pics={'แดง': 3, 'ขาว': 7, 'น้ำเงิน': 5, 'ดำ': 4}, per=5, a='น้ำเงิน', b='แดง'):
    return (pics[a] - pics[b]) * per


def check(pics={'แดง': 3, 'ขาว': 7, 'น้ำเงิน': 5, 'ดำ': 4}, per=5, a='น้ำเงิน', b='แดง'):
    return sum(per for _ in range(pics[a])) - sum(per for _ in range(pics[b]))
