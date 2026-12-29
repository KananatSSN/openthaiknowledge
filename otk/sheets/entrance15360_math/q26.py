"""ข้อ 26 — row 2 of A is (3, −1, −2), and A · adj A = (det A) I: row 2 times column 2 of adj A is −15 − 10 + 10 = −15.

The unknown a₁₂ is not needed. ``check`` finds a₁₂ from an entry of adj A, builds A and expands its determinant."""
ADJ = ((2, -5, -1), (-28, 10, -1), (17, -5, -1))
PARAMS = {'adj': ADJ, 'a11': ((-1, -2), (5, 8)), 'a32': ((1, -1), (3, -2))}
ANSWER = -15
VARIANTS = [{'adj': ((-3, 6, -3), (6, -12, 6), (-3, 6, -3)), 'a11': ((5, 6), (8, 9)), 'a32': ((1, 3), (4, 6))},
            {'adj': ((3, -1, -1), (-1, 3, -1), (-1, -1, 3)), 'a11': ((2, 1), (1, 2)), 'a32': ((2, 1), (1, 1))}]


def solve(adj=ADJ, a11=PARAMS['a11'], a32=PARAMS['a32']):
    row = (a32[1][0], a11[0][0], a11[0][1])
    return sum(row[k] * adj[k][1] for k in range(3))


def check(adj=ADJ, a11=PARAMS['a11'], a32=PARAMS['a32']):
    (e, f), (h, i) = a11
    (a, c), (d, _) = a32
    # adj[0][1] = −(b·i − c·h) gives b
    b = (c * h - adj[0][1]) / i
    # adj[1][0] = −(d·i − f·g) gives g
    g = (d * i + adj[1][0]) / f
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
