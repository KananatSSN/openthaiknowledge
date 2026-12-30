"""ข้อ 8 — r₁ has 7 pairs and r₂ = {(4, 2), (6, 3)} has 2, is not inside A × B and does not meet r₁: none of the four.

``check`` builds the relations; b is an element of B put in the place of 9."""
PARAMS = {'b': 9}
ANSWER = 'ไม่มี'
VARIANTS = [{'b': 7}]


def solve(b=9):
    # six pairs of r₁ do not use b
    n1 = 6 + sum(b % a == 0 for a in (2, 3, 6))
    n2 = 2 + (b % 2 == 0 and b // 2 in (2, 3, 6))
    return ', '.join(k for k, ok in (('ก', n1 == 6), ('ข', n2 == 1)) if ok) or 'ไม่มี'


def check(b=9):
    A, B = {2, 3, 6}, {3, 4, 6, 8, b}
    r1 = {(x, y) for x in A for y in B if y % x == 0}
    r2 = {(x, y) for x in B for y in A if x == 2 * y}
    good = (len(r1) == 6, len(r2) == 1, r1 | r2 <= {(x, y) for x in A for y in B}, bool(r1 & r2))
    return ', '.join(k for k, ok in zip('กขคง', good) if ok) or 'ไม่มี'
