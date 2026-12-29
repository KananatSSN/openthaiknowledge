"""ข้อ 6 — B = {1}: ∅ is a member of A and A ∩ B = ∅, so ก holds; ข is false; ค has a false "if" and holds.

``numbers`` are the numbers in A; the answer lists the correct statements. ``check`` builds the sets."""

PARAMS = {'numbers': (-1, 0, 3)}
ANSWER = 'ก, ค'
VARIANTS = [{'numbers': (1, 0, 3)}, {'numbers': (-1, 1)}, {'numbers': (2, 5)}]


def solve(numbers=(-1, 0, 3)):
    has = 1 in numbers                           # x³ = 1 has the single whole solution 1
    return ', '.join(k for k, t in (('ก', not has), ('ข', has), ('ค', True)) if t)


def check(numbers=(-1, 0, 3)):
    empty = frozenset()
    A = {empty, *numbers}
    B = {x for x in range(-50, 51) if x ** 3 == 1}
    first = empty in A and not (A & B)
    second = 1 not in B or B < A or B == A
    third = len(B) == 1 or {1} <= A
    return ', '.join(k for k, t in (('ก', first), ('ข', second), ('ค', third)) if t)
