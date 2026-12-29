"""ข้อ 27 — AB = (0 − 3)i + (4 − 0)j = −3i + 4j, which is not listed.

``check`` starts at A and tests where each option ends."""
PARAMS = {'a': (3, 0), 'b': (0, 4)}
ANSWER = '5'
VARIANTS = [{'a': (-3, 0)}, {'a': (0, 4), 'b': (3, 0)}]
_O = ((3, 4), (3, -4), (4, -3), (-4, -3))


def solve(a=(3, 0), b=(0, 4)):
    v = (b[0] - a[0], b[1] - a[1])
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == v) or '5'


def check(a=(3, 0), b=(0, 4)):
    return ', '.join(str(i) for i, (p, q) in enumerate(_O, 1) if (a[0] + p, a[1] + q) == b) or '5'
