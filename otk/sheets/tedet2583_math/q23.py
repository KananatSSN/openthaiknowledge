"""ข้อ 23 — C B G A F D H E: 2 + 8 + 7.

``check`` tests all orders; ask names the runners."""
from itertools import permutations

PARAMS = {'ask': 'BEH'}
ANSWER = 17
VARIANTS = [{'ask': 'CDF'}]


def solve(ask='BEH'):
    # G is third and A fourth, F and D follow each other, H = 4 + 3
    h = 7
    free = [p for p in (1, 2, 5, 6, 7, 8) if p != h]
    for f in (5, 6, 7):
        if f in free and f + 1 in free:
            rest = [p for p in free if p not in (f, f + 1)]
            place = {'C': rest[0], 'B': rest[1], 'E': rest[2], 'F': f, 'D': f + 1, 'H': h}
            return sum(place[c] for c in ask)
    return None


def check(ask='BEH'):
    out = set()
    for p in permutations('ABCDEFGH'):
        r = {c: k for k, c in enumerate(p, 1)}
        if abs(r['A'] - r['H']) == 3 and r['C'] < min(r['B'], r['E']) and r['G'] <= 3 < min(r['A'], r['F']) and r['B'] < r['H'] and r['A'] == r['G'] + 1 and r['D'] == r['F'] + 1:
            out.add(sum(r[c] for c in ask))
    return out.pop() if len(out) == 1 else None

