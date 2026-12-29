"""ข้อ 50 — 4·5·4 = 80 numbers start with 3 to 6. In 1 the last sign should be −, C(2n, n) = 2C(2n − 1, n − 1), and n − 2 = 3 gives n = 5.

``check`` lists events and numbers."""
from itertools import combinations, permutations
from math import comb

PARAMS = {'low': 300}
ANSWER = '3'
VARIANTS = [{'low': 200}]


def solve(low=300):
    return '3' if (7 - low // 100) * 20 == 80 else 'ไม่มี'


def check(low=300):
    E = [set(c) for k in range(4) for c in combinations(range(3), k)]
    one = all(len(a | b) == len(a) + len(b) + len(a & b) for a in E for b in E)
    two = all(comb(2 * n, n) == comb(2 * n - 1, n - 1) for n in range(1, 8))
    three = sum(100 * a + 10 * b + c > low for a, b, c in permutations(range(1, 7), 3)) == 80
    four = [n for n in range(2, 20) if n * (n - 1) * (n - 2) == 3 * n * (n - 1)] == [3]
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if v) or 'ไม่มี'
