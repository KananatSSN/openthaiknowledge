"""ข้อ 30 — (a ∗ b) ∗ c = abc/i² both ways, i is the identity and −1/a the inverse of a.

``check`` tests the laws on Gaussian numbers."""
PARAMS = {'op': 'product'}                      # ab/i, or a/(bi)
ANSWER = '1'
VARIANTS = [{'op': 'quotient'}]


def solve(op='product'):
    return '1' if op == 'product' else '2'


def check(op='product'):
    def star(a, b):
        return a * b / 1j if op == 'product' else a / (b * 1j)
    G = [complex(a, b) for a in range(-2, 3) for b in range(-2, 3) if a or b]

    def eq(a, b):
        return abs(a - b) < 1e-9
    if not all(eq(star(star(a, b), c), star(a, star(b, c))) for a in G for b in G for c in G[::5]):
        return '2'
    e = [e for e in G if all(eq(star(a, e), a) and eq(star(e, a), a) for a in G)]
    if not e:
        return '3'
    return '1' if all(eq(star(a, -1 / a), e[0]) for a in G) else '4'
