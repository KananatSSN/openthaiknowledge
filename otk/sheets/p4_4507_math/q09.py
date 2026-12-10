"""ข้อ 9 — 25/50, 32/50, 44/50, 80/50 increase (option 4).

The answer is the 1-based option that lists the fractions from least to greatest. ``solve`` and ``check`` test the options by different routes; both insist on exactly one."""

from fractions import Fraction

PARAMS = {'opts': [[(9, 12), (7, 12), (4, 12), (3, 12)], [(12, 17), (8, 17), (6, 17), (3, 17)], [(10, 20), (22, 20), (35, 20), (16, 20)], [(25, 50), (32, 50), (44, 50), (80, 50)]]}
ANSWER = 4
VARIANTS = [{'opts': [[(12, 17), (8, 17), (6, 17), (3, 17)], [(10, 20), (22, 20), (35, 20), (16, 20)], [(25, 50), (32, 50), (44, 50), (80, 50)], [(9, 12), (7, 12), (4, 12), (3, 12)]]}, {'opts': [[(3, 12), (4, 12), (7, 12), (9, 12)], [(12, 17), (8, 17), (6, 17), (3, 17)], [(10, 20), (22, 20), (35, 20), (16, 20)], [(25, 50), (32, 50), (54, 50), (50, 50)]]}, {'opts': [[(9, 12), (7, 12), (4, 12), (3, 12)], [(3, 17), (6, 17), (8, 17), (12, 17)], [(10, 20), (22, 20), (35, 20), (16, 20)], [(80, 50), (44, 50), (32, 50), (25, 50)]]}]


def solve(opts=[[(9, 12), (7, 12), (4, 12), (3, 12)], [(12, 17), (8, 17), (6, 17), (3, 17)], [(10, 20), (22, 20), (35, 20), (16, 20)], [(25, 50), (32, 50), (44, 50), (80, 50)]]):
    ok = [i + 1 for i, o in enumerate(opts) if all(Fraction(*o[k]) < Fraction(*o[k + 1]) for k in range(len(o) - 1))]
    return ok[0] if len(ok) == 1 else None


def check(opts=[[(9, 12), (7, 12), (4, 12), (3, 12)], [(12, 17), (8, 17), (6, 17), (3, 17)], [(10, 20), (22, 20), (35, 20), (16, 20)], [(25, 50), (32, 50), (44, 50), (80, 50)]]):
    ok = []
    for i, o in enumerate(opts):
        if sorted(o, key=lambda f: f[0] * 10 ** 6 // f[1]) == o and len({a * 10 ** 6 // b for a, b in o}) == len(o):
            ok.append(i + 1)
    return ok[0] if len(ok) == 1 else None
