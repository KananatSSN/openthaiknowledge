"""ข้อ 20 — Equal digits stand together in the largest number. The answer is the option number.

``check`` puts in digits; o lists the options."""
from itertools import permutations

PARAMS = {'o': ['AAAABBCCC', 'BBCCAAAAC', 'BBAAAACCC', 'CCCBBAAAA', 'AAAACCCBB']}
ANSWER = 2
VARIANTS = [{'o': ['BBCCAAAAC', 'BBAAAACCC', 'CCCBBAAAA', 'AAAACCCBB', 'AAAABBCCC']}]


def solve(o=['AAAABBCCC', 'BBCCAAAAC', 'BBAAAACCC', 'CCCBBAAAA', 'AAAACCCBB']):
    good = [k for k, t in enumerate(o, 1) if sum(x != y for x, y in zip(t, t[1:])) != 2]
    assert len(good) == 1
    return good[0]


def check(o=['AAAABBCCC', 'BBCCAAAAC', 'BBAAAACCC', 'CCCBBAAAA', 'AAAACCCBB']):
    seen = set()
    for a, b, c in permutations((9, 5, 1)):
        number = ''.join(sorted(f'{a}' * 4 + f'{b}' * 2 + f'{c}' * 3, reverse=True))
        seen.add(number.replace(str(a), 'A').replace(str(b), 'B').replace(str(c), 'C'))
    return next(k for k, t in enumerate(o, 1) if t not in seen)

