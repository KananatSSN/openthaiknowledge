"""ข้อ 17 — c² < 4a makes a positive, and b² < 4ac leaves no point on the x-axis: the curve opens upwards above the axis, graph A.

``check`` samples whole and half numbers; first = False drops the first condition."""
PARAMS = {'first': True}
ANSWER = 'A'
VARIANTS = [{'first': False}]


def solve(first=True):
    return 'A' if first else 'A, B'


def check(first=True):
    kinds = set()
    r = [k / 2 for k in range(-8, 9)]
    for a in r:
        for b in r:
            for c in r:
                if a and (not first or b * b < 4 * a * c) and c * c < 4 * a:
                    d = b * b - 4 * a * c
                    if a > 0 and d < 0:
                        kinds.add('A')
                    elif a > 0 and d > 0:
                        kinds.add('B')
                    elif a < 0:
                        kinds.add('C' if d < 0 else 'D' if d > 0 else 'E')
    return ', '.join(sorted(kinds))
