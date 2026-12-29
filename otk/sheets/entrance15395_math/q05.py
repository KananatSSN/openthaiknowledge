"""ข้อ 5 — ∅ ∈ {∅} and {∅} ∈ {{∅}}, but ∅ is not in {{∅}}.

``check`` builds the sets."""
PARAMS = {'second': 'in'}                       # B ∈ C, or B ⊂ C
ANSWER = '3'
VARIANTS = [{'second': 'subset'}]


def solve(second='in'):
    return '3' if second == 'in' else 'ไม่มี'


def check(second='in'):
    e = frozenset()
    s = frozenset([e])
    T = ((e, s, e), (e, e, s), (e, s, frozenset([s])), (e, s, frozenset([e, s])))
    ok = [str(i) for i, (a, b, c) in enumerate(T, 1) if a in b and (b in c if second == 'in' else b <= c) and a not in c]
    return ', '.join(ok) or 'ไม่มี'
