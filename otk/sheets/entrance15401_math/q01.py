"""ข้อ 1 — C is inside A ∪ B, so (A ∩ C) ∪ (B ∩ C) = (A ∪ B) ∩ C = C.

``check`` puts one element in each region of the picture."""
PARAMS = {'out': False}                         # C has a part outside A ∪ B
ANSWER = '1'
VARIANTS = [{'out': True}]


def solve(out=False):
    return 'ไม่มี' if out else '1'


def check(out=False):
    A, B, C = {1, 2, 4, 5}, {2, 3, 5, 6}, {4, 5, 6} | ({7} if out else set())
    t = ((A & C) | (B & C) == C, (A | C) & (B | C) == C, (C - A) | (C - B) == C,
         (A - C) | (B - C) == A | B, (C - A) & (C - B) == C - (A & B))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or 'ไม่มี'
