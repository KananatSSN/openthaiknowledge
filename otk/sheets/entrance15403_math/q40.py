"""ข้อ 40 — (A + B)(A − B) = A² − AB + BA − B², and here AB ≠ BA. The others are right: 1 multiplies out to I, det B = 0, B = Aᵗ and the cubes stand on the diagonal.

``check`` multiplies the matrices."""
PARAMS = {'b': ((1, 0), (1, 2))}                # the matrix B in statement 5
ANSWER = '5'
VARIANTS = [{'b': ((3, 0), (0, 3))}]


def solve(b=((1, 0), (1, 2))):
    # A = [[1, −1], [0, 2]]: AB = BA needs b₂₁ = 0 and b₂₂ − b₁₁ = −b₁₂
    return 'ไม่มี' if b[1][0] == 0 and b[1][1] - b[0][0] == -b[0][1] else '5'


def check(b=((1, 0), (1, 2))):
    def mul(p, q):
        return [[sum(x * y for x, y in zip(r, c)) for c in zip(*q)] for r in p]

    def add(p, q, s=1):
        return [[x + s * y for x, y in zip(r, t)] for r, t in zip(p, q)]
    E = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    one = mul([[1, 2, 3], [1, 3, 3], [1, 2, 4]], [[6, -2, -3], [-1, 1, 0], [-1, 0, 1]]) == E
    two = 3 * 2 - 1 * 6 == 0
    P = [[1, 2, 3], [2, 3, 1]]
    three = mul(P, [[1, 2], [2, 3], [3, 1]]) == mul(P, list(zip(*P)))
    D = [[1, 0, 0], [0, 2, 0], [0, 0, 3]]
    four = mul(D, mul(D, D)) == [[1, 0, 0], [0, 8, 0], [0, 0, 27]]
    A = [[1, -1], [0, 2]]
    five = mul(add(A, b), add(A, b, -1)) == add(mul(A, A), mul(b, b), -1)
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, five), 1) if not v) or 'ไม่มี'
