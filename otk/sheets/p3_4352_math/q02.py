"""ข้อ 2 — dogs have 6 pictures and birds 3; at 2 animals a picture that is 6 more dogs (option 4).

Each picture stands for `per` animals. The answer is (pictures of a − pictures of b) × per. ``check`` counts the animals picture by picture."""

PARAMS = {'pics': {'ไก่': 5, 'ปลา': 4, 'นก': 3, 'สุนัข': 6, 'แมว': 5}, 'a': 'สุนัข', 'b': 'นก', 'per': 2}
ANSWER = 6
VARIANTS = [{'per': 3}, {'b': 'ปลา'}, {'a': 'แมว', 'b': 'นก', 'per': 5}]


def solve(pics={'ไก่': 5, 'ปลา': 4, 'นก': 3, 'สุนัข': 6, 'แมว': 5}, a='สุนัข', b='นก', per=2):
    return (pics[a] - pics[b]) * per


def check(pics={'ไก่': 5, 'ปลา': 4, 'นก': 3, 'สุนัข': 6, 'แมว': 5}, a='สุนัข', b='นก', per=2):
    na = sum(per for _ in range(pics[a]))
    nb = sum(per for _ in range(pics[b]))
    return na - nb
