"""ข้อ 4 — 3 is not a member of A, so {1, 2, 3} ⊂ A is wrong.

``numbers`` and ``sets`` are the members of A. The answer lists the wrong choices. ``check`` builds the set."""
PARAMS = {'numbers': (1, 2), 'sets': ((1, 2), (1, 2, 3))}
ANSWER = (4,)
VARIANTS = [{'numbers': (1, 2, 3)}, {'numbers': (1,)}, {'sets': ((1, 2),)}]


def solve(numbers, sets):
    right = ((1, 2) in sets, (1, 2, 3) in sets, 1 in numbers and 2 in numbers, all(k in numbers for k in (1, 2, 3)))
    return tuple(i for i, r in enumerate(right, 1) if not r)


def check(numbers, sets):
    A = set(numbers) | {frozenset(s) for s in sets}
    two, three = frozenset((1, 2)), frozenset((1, 2, 3))
    return tuple(i for i, r in enumerate((two in A, three in A, two <= A, three <= A), 1) if not r)
