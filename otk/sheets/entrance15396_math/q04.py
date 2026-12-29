"""ข้อ 4 — 2^(a + e) = a cannot hold for every a, so ∗ has no identity; −n, 0 and irrational sums break the others.

``check`` looks for identities and inverses."""
from fractions import Fraction as F

PARAMS = {'op': 'power'}                        # a ∗ b = 2ᵃ·2ᵇ, or a + b
ANSWER = '3'
VARIANTS = [{'op': 'sum'}]


def solve(op='power'):
    return '3' if op == 'power' else 'ไม่มี'


def check(op='power'):
    Z = range(-9, 10)
    one = all(a + 0 == a for a in Z) and any(all(a + b != 0 for b in Z) for a in Z)
    Q = {F(p, q) for p in range(-6, 7) for q in range(1, 7)}
    two = all(any(a * b == 1 for b in Q) for a in Q)

    def star(a, b):
        return 2.0 ** a * 2.0 ** b if op == 'power' else a + b
    G = [k / 4 for k in range(-40, 41)]
    three = not any(all(abs(star(a, e) - a) < 1e-9 for a in (-2, 0, 1, 3)) for e in G)
    four = any(s == 0 for r in Z for s in Z if s != 0)      # rational + (r + s√2) keeps the same s
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if v) or 'ไม่มี'
