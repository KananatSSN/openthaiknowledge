"""ข้อ 9 — the sets come to {1, 2, 3, 4}, {1, 2, 3, 7}, {3, 4, 6} and {4}.

``check`` tests each number for membership."""
PARAMS = {'ask': True}
ANSWER = '3'
VARIANTS = [{'ask': False}]
_SAID = ({1, 2}, {1, 2, 7}, {3, 4, 6}, {6})


def solve(ask=True):
    A, B, C = {1, 2, 3, 4, 6}, {3, 5, 6, 7}, {4, 5, 6, 8, 9}
    right = (A - (B & C), (A | B) - C, A & (B | C), (C - B) & (A - B))
    return ', '.join(str(i) for i, (r, s) in enumerate(zip(right, _SAID), 1) if (r == s) == ask)


def check(ask=True):
    where = {1: 'A', 2: 'A', 3: 'AB', 4: 'AC', 5: 'BC', 6: 'ABC', 7: 'B', 8: 'C', 9: 'C'}
    tests = (lambda w: 'A' in w and not ('B' in w and 'C' in w), lambda w: ('A' in w or 'B' in w) and 'C' not in w,
             lambda w: 'A' in w and ('B' in w or 'C' in w), lambda w: w == 'AC')
    return ', '.join(str(i) for i, (t, s) in enumerate(zip(tests, _SAID), 1) if ({n for n, w in where.items() if t(w)} == s) == ask)
