"""ข้อ 7 — Statements 1 and 3 always hold; statement 2 only when the two numbers point the same way.

``check`` tests many pairs of Gaussian integers."""
PARAMS = {'same_way': False}                    # z₂ a positive multiple of z₁
ANSWER = '(1), (3)'
VARIANTS = [{'same_way': True}]


def solve(same_way=False):
    return '(1), (2), (3)' if same_way else '(1), (3)'


def check(same_way=False):
    Z = [complex(a, b) for a in range(-3, 4) for b in range(-3, 4)]
    P = [(z, z * k) for z in Z for k in (0.5, 1, 3)] if same_way else [(z, w) for z in Z for w in Z]
    t = (all(abs(abs(z.conjugate()) - abs(z)) < 1e-9 for z, _ in P),
         all(abs(abs(z + w) - abs(z) - abs(w)) < 1e-9 for z, w in P),
         all(abs(abs(z * w) - abs(z) * abs(w)) < 1e-9 for z, w in P))
    return ', '.join(f'({i})' for i, v in enumerate(t, 1) if v)
