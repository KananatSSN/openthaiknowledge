"""ข้อ 27 — four numbers whose pair products include 10, 16, 18, 40, 72 are 2, 5, 8, 9; the sixth product is m = 45 and 45 × 2 = 90.

The answer is m times the smallest number. ``check`` searches every quadruple."""

from fractions import Fraction

PARAMS = {'known': (10, 16, 18, 40, 72)}
ANSWER = 90
VARIANTS = [{'known': (6, 8, 12, 15, 20)}, {'known': (3, 6, 12, 14, 28)}, {'known': (2, 5, 10, 14, 35)}]


def solve(known=(10, 16, 18, 40, 72)):
    import math
    from itertools import combinations
    out = set()
    # products a·b, a·c, b·c of any three numbers give each number: a = √(ab·ac/bc)
    for trio in combinations(known, 3):
        for order in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
            ab, ac, bc = (trio[i] for i in order)
            a2 = Fraction(ab * ac, bc)
            if a2.denominator != 1 or math.isqrt(int(a2)) ** 2 != a2:
                continue
            a = math.isqrt(int(a2))
            b, c = Fraction(ab, a), Fraction(ac, a)
            for x in known:
                for y in (a, b, c):
                    d = Fraction(x, y)
                    nums = sorted([Fraction(a), b, c, d])
                    prods = sorted(p * q for p, q in combinations(nums, 2))
                    if all(v.denominator == 1 and v > 0 for v in nums) and len(set(nums)) == 4:
                        rest = list(prods)
                        ok = True
                        for kk in known:
                            if kk in rest:
                                rest.remove(kk)
                            else:
                                ok = False
                        if ok and len(rest) == 1:
                            out.add(int(rest[0] * nums[0]))
    return out.pop() if len(out) == 1 else tuple(sorted(out))


def check(known=(10, 16, 18, 40, 72)):
    from itertools import combinations
    top = max(known)
    out = set()
    for q in combinations(range(1, top + 1), 4):
        prods = sorted(a * b for a, b in combinations(q, 2))
        rest = list(prods)
        if all(k in rest and not rest.remove(k) for k in known):
            out.add(rest[0] * q[0])
    return out.pop() if len(out) == 1 else tuple(sorted(out))
