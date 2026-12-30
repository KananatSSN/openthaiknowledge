"""ข้อ 16 — A has 17 and 18, B 18 and 13, C 16 and 11, D 15 and 14.

``check`` tries all orders; w lists the boys and girls of the classes."""
from itertools import permutations

PARAMS = {'w': ((15, 14), (18, 13), (16, 11), (17, 18))}
ANSWER = 56
VARIANTS = [{'w': ((15, 16), (18, 13), (17, 11), (17, 18))}]


def solve(w=((15, 14), (18, 13), (16, 11), (17, 18))):
    for A in w:
        for B in w:
            if B[0] == A[0] + 1 and B[0] > B[1]:
                rest = [r for r in w if r not in (A, B)]
                for C, D in (rest, rest[::-1]):
                    if C[0] > C[1] and 2 * C[0] == A[1] + D[1]:
                        return sum(C) + sum(D)
    return None


def check(w=((15, 14), (18, 13), (16, 11), (17, 18))):
    out = set()
    for A, B, C, D in permutations(w):
        if A[0] == B[0] - 1 and min(B[0] - B[1], C[0] - C[1]) > 0 and 2 * C[0] == A[1] + D[1]:
            out.add(sum(C) + sum(D))
    return out.pop() if len(out) == 1 else None

