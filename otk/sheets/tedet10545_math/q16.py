"""ข้อ 16 — 15°, 75°, 90° and 30°, 45°, 105°. The answer is the option number.

``check`` builds both triangles from two of the angles each."""
from itertools import combinations

PARAMS = {'o': ['acute acute', 'obtuse obtuse', 'acute obtuse', 'isosceles acute', 'right obtuse']}
ANSWER = 5
VARIANTS = [{'o': ['obtuse obtuse', 'acute obtuse', 'isosceles acute', 'right obtuse', 'acute acute']}]


def solve(o=['acute acute', 'obtuse obtuse', 'acute obtuse', 'isosceles acute', 'right obtuse']):
    a = [45, 30, 15, 75, 105]
    a.append(360 - sum(a))
    kind = lambda t: 'right' if max(t) == 90 else 'obtuse' if max(t) > 90 else 'acute'
    found = set()
    for t in combinations(a, 3):
        if sum(t) == 180:
            rest = list(a)
            for x in t:
                rest.remove(x)
            found.add(tuple(sorted((kind(t), kind(rest)))))
    assert len(found) == 1
    return next(k for k, x in enumerate(o, 1) if tuple(sorted(x.split())) in found)


def check(o=['acute acute', 'obtuse obtuse', 'acute obtuse', 'isosceles acute', 'right obtuse']):
    a = [45, 30, 15, 75, 105]
    for i, j in combinations(range(5), 2):
        rest = sorted(a[k] for k in range(5) if k not in (i, j))
        third = 180 - a[i] - a[j]
        if sum(rest) == 180 and third > 0:
            names = {'right' if m == 90 else 'obtuse' if m > 90 else 'acute' for m in (max(rest), max(a[i], a[j], third))}
            return next(k for k, x in enumerate(o, 1) if set(x.split()) == names)

