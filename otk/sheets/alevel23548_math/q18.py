"""ข้อ 18 — C has 1,140 + 2,000 + 600 = 3,740 people; B differs by 900; A has 3,560, so C is the mode: only ก holds.

``check`` counts in units of 10 people; a1 is the percentage of A in group 1 (C takes the rest)."""
PARAMS = {'a1': 42}
ANSWER = 'ก'
VARIANTS = [{'a1': 50}]


def solve(a1=42):
    c = 30 * (80 - a1) + 50 * 40 + 20 * 30
    a = 30 * a1 + 50 * 30 + 20 * 40
    b = 30 * 20 + 50 * 30 + 20 * 30
    facts = (('ก', c == 3740), ('ข', 50 * 30 - 30 * 20 == 1000), ('ค', a > max(b, c)))
    return ', '.join(k for k, ok in facts if ok) or 'ไม่มี'


def check(a1=42):
    size = {1: 3000, 2: 5000, 3: 2000}
    share = {1: {'A': a1, 'B': 20, 'C': 80 - a1}, 2: {'A': 30, 'B': 30, 'C': 40}, 3: {'A': 40, 'B': 30, 'C': 30}}
    people = [(g, k) for g in size for k in 'ABC' for _ in range(size[g] * share[g][k] // 1000)]
    assert len(people) == 1000
    total = {k: sum(p[1] == k for p in people) for k in 'ABC'}
    tests = {'ก': total['C'] == 374, 'ข': people.count((2, 'B')) - people.count((1, 'B')) == 100,
             'ค': max(total, key=total.get) == 'A'}
    return ', '.join(k for k, ok in tests.items() if ok) or 'ไม่มี'
