"""ข้อ 30 — Jupiter, Saturn, Uranus, Neptune, Mars: 3 · 4.

``check`` tries all orders; o lists the pairs larger–smaller."""
from itertools import permutations

PARAMS = {'o': ('SM', 'SU', 'NM', 'UN', 'JS')}
ANSWER = 12
VARIANTS = [{'o': ('SM', 'SU', 'UN', 'NJ', 'JM')}]


def solve(o=('SM', 'SU', 'NM', 'UN', 'JS')):
    bigger = {p: {a for a, b in o if b == p} for p in 'MJSUN'}
    for _ in range(5):
        bigger = {p: s | {t for q in s for t in bigger[q]} for p, s in bigger.items()}
    return (len(bigger['U']) + 1) * (len(bigger['N']) + 1)


def check(o=('SM', 'SU', 'NM', 'UN', 'JS')):
    found = {(w.index('U') + 1, w.index('N') + 1) for w in permutations('MJSUN') if all(w.index(a) < w.index(b) for a, b in o)}
    a, b = found.pop()
    return a * b if not found else None
