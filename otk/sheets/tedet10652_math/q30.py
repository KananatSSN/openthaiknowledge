"""ข้อ 30 — Signs 3 and 4 are true.

``check`` goes through the true signs; s lists what each sign says about a path or a sign."""
from itertools import combinations, product

PARAMS = {'s': [('not', 3), ('true', 5), ('false', 1), ('at', 3), ('false', 3)]}
ANSWER = 3
VARIANTS = [{'s': [('not', 4), ('true', 5), ('false', 1), ('at', 4), ('false', 3)]}]


def solve(s=[('not', 3), ('true', 5), ('false', 1), ('at', 3), ('false', 3)]):
    good = set()
    for path in range(1, 6):
        for v in product((False, True), repeat=5):
            says = [{'at': a == path, 'not': a != path, 'true': v[a - 1], 'false': not v[a - 1]}[k] for k, a in s]
            if sum(v) == 2 and says == list(v):
                good.add(path)
    assert len(good) == 1
    return good.pop()


def check(s=[('not', 3), ('true', 5), ('false', 1), ('at', 3), ('false', 3)]):
    good = []
    for pair in combinations(range(1, 6), 2):
        for path in range(1, 6):
            fits = True
            for number, (k, a) in enumerate(s, 1):
                if k in ('at', 'not'):
                    right = (a == path) == (k == 'at')
                else:
                    right = (a in pair) == (k == 'true')
                fits = fits and right == (number in pair)
            if fits:
                good.append(path)
    return good[0] if len(set(good)) == 1 else None
