"""ข้อ 3 — XXX + YYY + ZZZ = 111(X + Y + Z) must read ZYYX: 111 × 18 = 1998, so Z = 1, Y = 9 and X = 8.

The answer is X. ``b`` is the number base (10 on the paper). ``solve`` runs over the digit sum; ``check`` tries every digit triple."""

PARAMS = {'b': 10}
ANSWER = 8
VARIANTS = [{'b': 6}, {'b': 8}, {'b': 12}]
NOTE = 'Variants pose the same puzzle in other bases, each with one solution.'


def solve(b=10):
    r = b * b + b + 1
    out = set()
    for s in range(3, 3 * b):
        v = r * s
        if b ** 3 <= v < b ** 4:
            Z, Y1, Y2, X = v // b ** 3, v // (b * b) % b, v // b % b, v % b
            if Y1 == Y2 and len({X, Y1, Z}) == 3 and 0 not in (X, Y1, Z) and X + Y1 + Z == s:
                out.add(X)
    return out.pop() if len(out) == 1 else tuple(sorted(out))


def check(b=10):
    from itertools import permutations
    r = b * b + b + 1
    out = {X for X, Y, Z in permutations(range(1, b), 3) if r * (X + Y + Z) == Z * b ** 3 + Y * b * b + Y * b + X}
    return out.pop() if len(out) == 1 else tuple(sorted(out))
