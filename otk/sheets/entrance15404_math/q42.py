"""ข้อ 42 — AB = I gives BA = I, which is its own inverse. 1 fails for det A = 0; (ABCᵗ)ᵗ = CBᵗAᵗ; det is not additive, and det(AB) is the product.

``check`` tests matrices."""
PARAMS = {'order': 'AB'}                        # the right side of 3: AᵗBᵗC, or CBᵗAᵗ
ANSWER = '2'
VARIANTS = [{'order': 'CBA'}]


def solve(order='AB'):
    return '2' if order == 'AB' else '2, 3'


def check(order='AB'):
    def mul(p, q):
        return [[sum(x * y for x, y in zip(r, c)) for c in zip(*q)] for r in p]

    def tr(p):
        return [list(r) for r in zip(*p)]

    def det(m):
        (a, b, c), (d, e, f), (g, h, i) = m
        return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    E = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    A, B, C = [[1, 2, 3], [1, 3, 3], [1, 2, 4]], [[6, -2, -3], [-1, 1, 0], [-1, 0, 1]], [[1, 0, 2], [0, 3, 1], [4, 1, 0]]
    Z = [[1, 1, 1]] * 3                         # its three rows are equal, so x + y + z would be 1, 2 and 3
    one = det(Z) != 0
    two = mul(A, B) == E and mul(mul(B, A), mul(B, A)) == E
    left = tr(mul(mul(A, B), tr(C)))
    three = all(tr(mul(mul(P, Q), tr(R))) == (mul(mul(tr(P), tr(Q)), R) if order == 'AB' else mul(mul(R, tr(Q)), tr(P)))
                for P, Q, R in ((A, C, B), (C, B, A), (A, B, C))) and bool(left)
    four = det([[x + y for x, y in zip(r, s)] for r, s in zip(A, C)]) == det(A) + det(C)
    five = det(mul(A, C)) == det(A) + det(C)
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, five), 1) if v)
