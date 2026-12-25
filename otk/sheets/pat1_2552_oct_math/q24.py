"""ข้อ 24 — จ is not on 2, 4 or 6, so จ is on 3 and ฉ on 2: choice 3. ก and ง can change places on 4 and 6.

``c`` and ``b`` are the chairs of ค and ข. The answer lists the statements that must hold. ``check`` lists all seatings."""
from itertools import permutations

PARAMS = {'c': 1, 'b': 5}
ANSWER = (3,)
VARIANTS = [{'b': 3}, {'c': 6, 'b': 2}, {'b': 6}]


def solve(c, b):
    f = {j - 1 for j in range(2, 7) if not {j, j - 1} & {c, b} and abs(j - c) > 1 and abs(j - b) > 1}
    return (3,) if f == {2} else ()


def check(c, b):
    rows = [r for r in permutations('กขคงจฉ') if r[c - 1] == 'ค' and r[b - 1] == 'ข' and r.index('จ') - r.index('ฉ') == 1
            and abs(r.index('จ') - r.index('ค')) > 1 and abs(r.index('จ') - r.index('ข')) > 1]
    claims = (('ก', 4), ('ก', 6), ('ฉ', 2), ('ง', 6))
    return tuple(i for i, (n, k) in enumerate(claims, 1) if all(r[k - 1] == n for r in rows))
