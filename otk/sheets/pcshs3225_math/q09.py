"""ข้อ 1.9 — smile + sun = 12 and 2/smile + 3/sun = 1 hold for (3, 9) and (8, 4): the smiles add to 11.

The answer is the sum of the possible smiles. ``solve`` uses (S − 2)(U − 3) = 6; ``check`` tries every pair."""

from fractions import Fraction

PARAMS = {'s': 12, 'a': 2, 'b': 3}
ANSWER = 11
VARIANTS = [{'s': 16}, {'s': 10}, {'a': 1, 'b': 4, 's': 9}]


def solve(s=12, a=2, b=3):
    out = []
    k = a * b
    for d in range(1, k + 1):
        if k % d == 0:
            S, U = a + d, b + k // d
            if S + U == s:
                out.append(S)
    return sum(out)


def check(s=12, a=2, b=3):
    return sum(S for S in range(1, s) if Fraction(a, S) + Fraction(b, s - S) == 1)
