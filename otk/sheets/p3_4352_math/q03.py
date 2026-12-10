"""ข้อ 3 — cats have 5 pictures and fish 4; at 2 animals a picture that is 2 more cats (option 2).

Each picture stands for `per` animals. The answer is (pictures of a − pictures of b) × per. ``check`` counts the animals picture by picture."""

PARAMS = {'pics': {'ไก่': 5, 'ปลา': 4, 'นก': 3, 'สุนัข': 6, 'แมว': 5}, 'a': 'แมว', 'b': 'ปลา', 'per': 2}
ANSWER = 2
VARIANTS = [{'per': 4}, {'b': 'นก'}, {'a': 'สุนัข', 'b': 'ปลา', 'per': 3}]


def solve(pics={'ไก่': 5, 'ปลา': 4, 'นก': 3, 'สุนัข': 6, 'แมว': 5}, a='แมว', b='ปลา', per=2):
    return (pics[a] - pics[b]) * per


def check(pics={'ไก่': 5, 'ปลา': 4, 'นก': 3, 'สุนัข': 6, 'แมว': 5}, a='แมว', b='ปลา', per=2):
    na = sum(per for _ in range(pics[a]))
    nb = sum(per for _ in range(pics[b]))
    return na - nb
