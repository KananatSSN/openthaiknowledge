"""ข้อ 15 — three positive integers summing to 26, two with product 48, the product of all three divisible by 5: only 4, 10, 12 (4·12 = 48),
so the largest minus the smallest is 8 (option 3).

The answer is the difference. ``solve`` runs over factor pairs of P; ``check`` over all triples.
"""

PARAMS = {"S": 26, "P": 48, "d": 5}
ANSWER = 8
VARIANTS = [{"S": 20}, {"P": 36, "S": 22}, {"d": 7, "S": 21}]


def _one(hits):
    return hits.pop() if len(hits) == 1 else None


def solve(S=26, P=48, d=5):
    hits = set()
    for a in range(1, P + 1):
        if P % a == 0:
            c = S - a - P // a
            if c > 0 and (P * c) % d == 0:
                t = sorted((a, P // a, c))
                hits.add(t[2] - t[0])
    return _one(hits)


def check(S=26, P=48, d=5):
    hits = set()
    for a in range(1, S):
        for b in range(a, S):
            c = S - a - b
            if c >= b and (a * b == P or a * c == P or b * c == P) and (a * b * c) % d == 0:
                hits.add(c - a)
    return _one(hits)
