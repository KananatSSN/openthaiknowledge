"""ข้อ 25 — lime has 4 pictures and vanilla 5; at 5 pupils a picture, lime has 5 fewer pupils.

The answer is (pictures of b − pictures of a) × per. ``check`` counts pupils picture by picture."""

PARAMS = {'pics': {'สตรอว์เบอร์รี่': 5, 'ช็อกโกแลต': 6, 'มะนาว': 4, 'วานิลลา': 5}, 'a': 'มะนาว', 'b': 'วานิลลา', 'per': 5}
ANSWER = 5
VARIANTS = [{'per': 3}, {'b': 'ช็อกโกแลต'}, {'a': 'สตรอว์เบอร์รี่', 'b': 'ช็อกโกแลต', 'per': 4}]


def solve(pics={'สตรอว์เบอร์รี่': 5, 'ช็อกโกแลต': 6, 'มะนาว': 4, 'วานิลลา': 5}, a='มะนาว', b='วานิลลา', per=5):
    return (pics[b] - pics[a]) * per


def check(pics={'สตรอว์เบอร์รี่': 5, 'ช็อกโกแลต': 6, 'มะนาว': 4, 'วานิลลา': 5}, a='มะนาว', b='วานิลลา', per=5):
    nb = sum(per for _ in range(pics[b]))
    na = sum(per for _ in range(pics[a]))
    return nb - na
