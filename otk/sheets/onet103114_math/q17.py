"""ข้อ 17 — Only 4 of the roots −1 and 4 is a counting number, so C = {4}; (A ∩ C) ∪ B is B, which holds 4: option 5 is wrong.

``root`` is the positive root in C. The answer lists the wrong options. ``check`` tests members one by one."""

PARAMS = {'root': 4}
ANSWER = '5'
VARIANTS = [{'root': 12}, {'root': 3}, {'root': 30}]


def solve(root=4):
    A, B, C = set(range(1, 11)), {4, 8, 12, 16, 20}, {root}
    true = (A & C == B & C, B | C == B, A & B == {4, 8}, B - A == {12, 16, 20}, (A & C) | B == {8, 12, 16, 20})
    return ', '.join(str(i) for i, t in enumerate(true, 1) if not t)


def check(root=4):
    def a(x):
        return x <= 10

    def b(x):
        return x % 4 == 0 and x <= 20

    def c(x):
        return (x + 1) * (x - root) == 0
    wrong = set()
    for x in range(1, 60):
        pairs = ((a(x) and c(x), b(x) and c(x)), (b(x) or c(x), b(x)), (a(x) and b(x), x in (4, 8)),
                 (b(x) and not a(x), x in (12, 16, 20)), (a(x) and c(x) or b(x), x in (8, 12, 16, 20)))
        wrong |= {i for i, (p, q) in enumerate(pairs, 1) if p != q}
    return ', '.join(map(str, sorted(wrong)))
