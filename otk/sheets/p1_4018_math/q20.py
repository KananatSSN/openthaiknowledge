"""ข้อ 20 — rabbits 8 pictures and horses 3, one animal a picture: 5 more rabbits (option 2).

The answer is (a − b) × per. ``check`` counts animals picture by picture."""

PARAMS = {'a': 8, 'b': 3, 'per': 1}
ANSWER = 5
VARIANTS = [{'a': 9}, {'per': 2}, {'a': 6, 'b': 5, 'per': 3}]


def solve(a=8, b=3, per=1):
    return (a - b) * per


def check(a=8, b=3, per=1):
    return sum(per for _ in range(a)) - sum(per for _ in range(b))
