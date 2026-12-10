"""ข้อ 20 — swings 9 pictures and rocking springs 8, one pupil a picture: 1 more (option 1).

The answer is (a − b) × per. ``check`` counts pupils picture by picture."""

PARAMS = {'a': 9, 'b': 8, 'per': 1}
ANSWER = 1
VARIANTS = [{'a': 10}, {'per': 2}, {'a': 7, 'b': 3, 'per': 3}]


def solve(a=9, b=8, per=1):
    return (a - b) * per


def check(a=9, b=8, per=1):
    return sum(per for _ in range(a)) - sum(per for _ in range(b))
