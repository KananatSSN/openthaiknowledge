"""ข้อ 4 — The first four sets use 5, 6 or 2 twice with different partners; the empty set is a function.

``check`` applies the definition; fix = True changes (5, C) of the first set to (3, C)."""
PARAMS = {'fix': False}
ANSWER = 'จ'
VARIANTS = [{'fix': True}]


def solve(fix=False):
    return 'ก, จ' if fix else 'จ'


def check(fix=False):
    sets = ([(2, 'I'), (5, 'T'), (6, 'M'), (3 if fix else 5, 'C')], [(2, 'I'), (5, 'T'), (6, 'M'), (6, 'C')],
            [(2, 'I'), (0, 'T'), (2, 'M'), (2, 'C')], [(2, 'I'), (0, 'T'), (2, 'M'), (3, 'C')], [])
    return ', '.join(k for k, r in zip('กขคงจ', sets) if all(y == z for x, y in r for w, z in r if x == w))
