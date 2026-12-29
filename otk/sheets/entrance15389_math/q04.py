"""ข้อ 4 — C lies in B and touches the disc at (0, 4) only, so (B − A) ∩ C lacks that point.

``check`` works with a grid of halves."""
PARAMS = {'r2': 16}                             # x² + y² ≤ r2
ANSWER = '3'
VARIANTS = [{'r2': 32}]


def solve(r2=16):
    # with r2 = 32 all of C is in the disc
    return '3' if r2 == 16 else '1, 3'


def check(r2=16):
    v = [k / 2 for k in range(-12, 13)]
    A = {(x, y) for x in v for y in v if x * x + y * y <= r2}
    B = {(x, y) for x in v for y in v if x * x <= 4 * y}
    C = {(x, 4) for x in v if -4 <= x <= 4}
    truth = (A & (B & C) == {(0, 4)}, bool(A - B), (B - A) & C == C, not C - B)
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if not t)
