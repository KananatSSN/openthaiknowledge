"""ข้อ 2 — (A − B) ∩ (A − C) is the part in A only and (B ∩ C) − (A ∩ B ∩ C) the part in B and C but not A: picture 1.

``pictures`` holds the shaded regions of each picture. The answer is the number of the picture. ``check`` gives each region one member."""
PICTURES = (('A', 'BC'), ('A', 'ABC'), ('AB', 'AC', 'BC'), ('A', 'B', 'C'))
PARAMS = {'pictures': PICTURES}
ANSWER = '1'
VARIANTS = [{'pictures': PICTURES[1:] + PICTURES[:1]}, {'pictures': PICTURES[1:]}]


def solve(pictures=PICTURES):
    regions = ('A', 'B', 'C', 'AB', 'AC', 'BC', 'ABC')
    wanted = {r for r in regions if ('A' in r and 'B' not in r and 'C' not in r) or ('B' in r and 'C' in r and 'A' not in r)}
    return ', '.join(str(i) for i, p in enumerate(pictures, 1) if set(p) == wanted) or 'ไม่มี'


def check(pictures=PICTURES):
    A, B, C = ({r for r in ('A', 'B', 'C', 'AB', 'AC', 'BC', 'ABC') if s in r} for s in 'ABC')
    value = ((A - B) & (A - C)) | ((B & C) - (A & B & C))
    return ', '.join(str(i) for i, p in enumerate(pictures, 1) if value == set(p)) or 'ไม่มี'
