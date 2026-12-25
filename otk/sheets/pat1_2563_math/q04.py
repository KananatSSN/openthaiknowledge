"""ข้อ 4 — r⁻¹ sends 1 to both ±3 (ก wrong); r ∩ r⁻¹ = {(−1, −1), (0, −2), (−2, 0)} (ข right); the range stops at 1, so
D ∩ R ≠ D (ค wrong).

A is {−m, …, m} and r is y = |x| − s; ``count`` is the number claimed in ข. ``check`` works from the list of pairs."""
PARAMS = {'m': 3, 's': 2, 'count': 3}
ANSWER = 'ข'
VARIANTS = [{'m': 4}, {'s': 0, 'count': 4}, {'s': 6}, {'m': 5, 's': 3, 'count': 5}]


def solve(m, s, count):
    f = {x: abs(x) - s for x in range(-m, m + 1) if -m <= abs(x) - s <= m}
    one_to_one = len(set(f.values())) == len(f)
    both = sum(1 for x, y in f.items() if f.get(y) == x)
    return ''.join(n for n, t in zip('กขค', (one_to_one, both == count, set(f) <= set(f.values()))) if t) or 'ไม่มี'


def check(m, s, count):
    A = range(-m, m + 1)
    r = [(x, y) for x in A for y in A if y == abs(x) - s]
    inverse = [(y, x) for x, y in r]
    is_function = all(p == q or p[0] != q[0] for p in inverse for q in inverse)
    shared = [p for p in r if p in inverse]
    D, R = {x for x, _ in r}, {y for _, y in r}
    return ''.join(n for n, t in zip('กขค', (is_function, len(shared) == count, D & R == D)) if t) or 'ไม่มี'
