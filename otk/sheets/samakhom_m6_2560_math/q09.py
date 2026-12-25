"""ข้อ 9 — from S to 1, then with chance ½ to 3 and ½ on to 2, or back to S and to 1 again: e = ¼ + ¼e, so 1/3 (the same through 2).

``p`` is the chance of a step the way S → 1 → 3 → 2 → S. ``check`` follows the chances step by step."""
from fractions import Fraction

PARAMS = {'p': Fraction(1, 2)}
ANSWER = Fraction(1, 3)
VARIANTS = [{'p': Fraction(1, 3)}, {'p': Fraction(3, 4)}, {'p': Fraction(1, 10)}]


def solve(p):
    q = 1 - p
    return (p ** 3 + q ** 3) / (1 - p * q)


def check(p):
    ring = 'S132'
    now, good = {('S', 'S', 0): 1.0}, 0
    for _ in range(300):
        after = {}
        for (at, seen, third), w in now.items():
            for step, chance in ((1, p), (-1, 1 - p)):
                to = ring[(ring.index(at) + step) % 4]
                new = seen if to in seen else seen + to
                k = third + (to == '3')
                if len(new) == 4:
                    good += w * float(chance) * (new[2] == '3' and k == 1 and at == '3')
                else:
                    after[to, new, k] = after.get((to, new, k), 0) + w * float(chance)
        now = after
    return good
