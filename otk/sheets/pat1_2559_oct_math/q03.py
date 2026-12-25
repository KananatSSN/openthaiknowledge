"""ข้อ 3 — ก needs C ⊂ A (try A = B = ∅, C = {1}); ข fails for A = {1, 2}, B = {1}, since {1, 2} ⊄ {2}; in ค both sides
are chains ∅, {∅}, … and the smaller lies in the larger. Only ค holds.

``c_in_a`` adds the condition C ⊂ A to ก; ``depth`` counts the P's on each side of ค. ``check`` builds the sets."""
from itertools import product

PARAMS = {'c_in_a': False, 'depth': (2, 3)}
ANSWER = 'ค'
VARIANTS = [{'c_in_a': True}, {'depth': (3, 2)}, {'c_in_a': True, 'depth': (4, 1)}]


def solve(c_in_a, depth):
    return ('ก' if c_in_a else '') + ('ค' if depth[0] <= depth[1] else '') or 'ไม่มี'


def power(s):
    out = [frozenset()]
    for x in s:
        out += [t | {x} for t in out]
    return frozenset(out)


def check(c_in_a, depth):
    first = second = True
    for A, B, C in product(power((0, 1)), repeat=3):
        if not c_in_a or C <= A:
            first &= (A & B) | C == A & (B | C)
        second &= power(A) - power(B) <= power(A - B)

    def tower(n):
        s = frozenset()
        for _ in range(n):
            s = power(s)
        return s
    third = tower(depth[0]) <= tower(depth[1])
    return ''.join(n for n, t in zip('กขค', (first, second, third)) if t) or 'ไม่มี'
