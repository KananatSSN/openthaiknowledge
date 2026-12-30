"""ข้อ 129 — det A = (a − 1)²(a + 1) = ±1: a = 0 and (1 ± √5)/2 for 1, and one number below −1 for −1: four.

``check`` counts sign changes of the expanded determinant; d is the size of det A."""
PARAMS = {'d': 1}
ANSWER = 4
VARIANTS = [{'d': 2}]


def solve(d=1):
    # (a − 1)²(a + 1) rises to 32/27 at a = −1/3, falls to 0 at a = 1 and rises again
    return (3 if d < 32 / 27 else 1) + 1


def check(d=1):
    def det(a):
        rows = ((1, 1, 1), (1, a, 1), (1, 1, a * a))
        (p, q, r), (s, t, u), (v, w, x) = rows
        return p * (t * x - u * w) - q * (s * x - u * v) + r * (s * w - t * v)
    xs = [-5.0013 + k / 200 for k in range(2000)]
    return sum((det(a) - e) * (det(b) - e) < 0 for e in (d, -d) for a, b in zip(xs, xs[1:]))
