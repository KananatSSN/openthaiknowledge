"""ข้อ 11 — 65 − 62.

``check`` compares the darts ring by ring; a and b count the 8s, 9s and 10s."""
PARAMS = {'a': (2, 4, 1), 'b': (1, 3, 3)}
ANSWER = 3
VARIANTS = [{'a': (2, 3, 2), 'b': (1, 3, 3)}]


def solve(a=(2, 4, 1), b=(1, 3, 3)):
    return abs(sum(n * v for n, v in zip(a, (8, 9, 10))) - sum(n * v for n, v in zip(b, (8, 9, 10))))


def check(a=(2, 4, 1), b=(1, 3, 3)):
    one = sorted([8] * a[0] + [9] * a[1] + [10] * a[2])
    two = sorted([8] * b[0] + [9] * b[1] + [10] * b[2])
    assert len(one) == len(two) == 7
    return abs(sum(y - x for x, y in zip(one, two)))

