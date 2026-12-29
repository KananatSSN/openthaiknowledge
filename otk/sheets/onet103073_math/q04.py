"""ข้อ 4 — Only (2a − 4)³ = 2³(a − 2)³ holds for every a.

a = 1 refutes options 1–4. ``k`` is the factor taken out in option 5 (8 in the paper). The answer lists the
identities. ``check`` compares the sides at many values."""

PARAMS = {'k': 8}
ANSWER = '5'
VARIANTS = [{'k': 2}, {'k': 4}]


def solve(k=8):
    # squares of the sides where there is a root, at a = 1: none of the first four agrees
    a = 1
    pairs = ((-2 * abs(a + 2), abs(-2 * a - 4)), (a * a + 9, (abs(a) + 3) ** 2),
             (4 * (a * a + 1), 2 * a * a + 2), ((a - 2) ** 2, a * a - 4))
    assert all(x != y for x, y in pairs)
    return '5' if k == 2 ** 3 else 'ไม่มี'


def check(k=8):
    good = {1, 2, 3, 4, 5}
    for n in range(-20, 21):
        a = n / 4
        sides = ((-2 * abs(a + 2), abs(-2 * a - 4)), ((a * a + 9) ** 0.5, abs(a) + 3),
                 (2 * (a * a + 1) ** 0.5, (2 * a * a + 2) ** 0.5), ((a - 2) ** 2, a * a - 4),
                 ((2 * a - 4) ** 3, k * (a - 2) ** 3))
        good -= {i for i, (x, y) in enumerate(sides, 1) if abs(x - y) > 1e-9}
    return ', '.join(map(str, sorted(good))) or 'ไม่มี'
