"""ข้อ 50 — with the conditions of item 49 (also ฉ just behind ค) the orders all have ง behind ข: choice 3.

``j`` is the place 4 of จ. The answer lists the statements true in every order. ``solve`` builds the orders place by place; ``check``
lists all of them."""
from itertools import permutations

PARAMS = {'j': 4}
ANSWER = (3,)
VARIANTS = [{'j': 1}, {'j': 6}, {'j': 3}]
CLAIMS = (lambda p: p['ง'] == 2, lambda p: p['ค'] == 3, lambda p: p['ง'] > p['ข'], lambda p: p['ข'] > p['จ'])


def solve(j):
    good = [True] * 4

    def grow(row, left):
        if not left:
            p = {n: k for k, n in enumerate(row, 1)}
            for i, c in enumerate(CLAIMS):
                good[i] &= c(p)
            return
        for n in left:
            last = row[-1] if row else ''
            if (n == 'จ') != (len(row) + 1 == j) or (n == 'ฉ') != (last == 'ค') or {n, last} == {'ข', 'ฉ'}:
                continue
            if n == 'ก' and 'ฉ' not in row:
                continue
            if last in ('ก', 'ง') and ('ก' in left) != ('ง' in left) and n not in ('ก', 'ง'):
                continue
            grow(row + n, left.replace(n, ''))
    grow('', 'กขคงจฉ')
    return tuple(i for i, g in enumerate(good, 1) if g)


def check(j):
    rows = [{n: k for k, n in enumerate(r, 1)} for r in permutations('กขคงจฉ')]
    rows = [p for p in rows if abs(p['ฉ'] - p['ข']) > 1 and p['ฉ'] < p['ก'] and abs(p['ก'] - p['ง']) == 1 and p['จ'] == j
            and p['ฉ'] - p['ค'] == 1]
    return tuple(i for i, c in enumerate(CLAIMS, 1) if all(map(c, rows)))
