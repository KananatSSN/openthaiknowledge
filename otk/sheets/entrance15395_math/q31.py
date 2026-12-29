"""ข้อ 31 — B swaps the last two axes, which turns the cycle A into its reverse A² = A⁻¹.

``check`` multiplies the matrices."""
PARAMS = {'swap': True}                         # B as printed, or B = I
ANSWER = '1'
VARIANTS = [{'swap': False}]


def solve(swap=True):
    return '1' if swap else '2'


def check(swap=True):
    def mul(p, q):
        return tuple(tuple(sum(p[i][k] * q[k][j] for k in range(3)) for j in range(3)) for i in range(3))
    e = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    a = ((0, 1, 0), (0, 0, 1), (1, 0, 0))
    b = ((1, 0, 0), (0, 0, 1), (0, 1, 0)) if swap else e
    if mul(b, b) != e:
        return None
    r = mul(mul(b, a), b)                       # B is its own inverse
    return next(str(i) for i, o in enumerate((mul(a, a), a, e, b), 1) if o == r)
