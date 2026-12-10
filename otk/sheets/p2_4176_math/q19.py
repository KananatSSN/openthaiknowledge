"""ข้อ 19 — Friday 8 and Wednesday 5 pictures at 5 cupcakes: 15 more on Friday (option 2).

The answer is (pictures of a − pictures of b) × per. ``check`` counts cupcakes picture by picture."""

PARAMS = {'pics': {'จันทร์': 5, 'อังคาร': 7, 'พุธ': 5, 'พฤหัสบดี': 4, 'ศุกร์': 8}, 'a': 'ศุกร์', 'b': 'พุธ', 'per': 5}
ANSWER = 15
VARIANTS = [{'per': 4}, {'b': 'พฤหัสบดี'}, {'a': 'อังคาร', 'b': 'จันทร์', 'per': 3}]


def solve(pics={'จันทร์': 5, 'อังคาร': 7, 'พุธ': 5, 'พฤหัสบดี': 4, 'ศุกร์': 8}, a='ศุกร์', b='พุธ', per=5):
    return (pics[a] - pics[b]) * per


def check(pics={'จันทร์': 5, 'อังคาร': 7, 'พุธ': 5, 'พฤหัสบดี': 4, 'ศุกร์': 8}, a='ศุกร์', b='พุธ', per=5):
    return sum(per for _ in range(pics[a])) - sum(per for _ in range(pics[b]))
