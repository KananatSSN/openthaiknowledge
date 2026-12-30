"""ข้อ 15 — All three are tautologies, so all are equivalent.

``check`` compares truth tables; second = 'or' writes (p ∨ q) → q in statement 2. The answer lists the equivalent pairs."""
from itertools import combinations, product

PARAMS = {'second': 'and'}
ANSWER = '12, 13, 23'
VARIANTS = [{'second': 'or'}]


def solve(second='and'):
    return '12, 13, 23' if second == 'and' else '13'


def check(second='and'):
    cases = list(product((True, False), repeat=2))
    tables = {'1': [not p or (not q or p) for p, q in cases],
              '2': [not (p and q if second == 'and' else p or q) or q for p, q in cases],
              '3': [p != q or (not p or q) for p, q in cases]}
    return ', '.join(a + b for a, b in combinations('123', 2) if tables[a] == tables[b])
