"""ข้อ 23 — x ∗ y = xy + x + y. Choice 2: the left is (x + 1)(y + 3) − 1 and the right (x + 1)(y + 4) − 2, not the same. The others hold.

The operation is pxy + x + y + q. The answer lists the wrong choices. ``check`` tries small numbers."""
PARAMS = {'p': 1, 'q': 0}
ANSWER = (2,)
VARIANTS = [{'p': 0}, {'q': 1}, {'p': 2, 'q': -1}]


def solve(p, q):
    # comparing coefficients: 1 needs p = 1; 2 leaves x + q; 3 is the associative law, pq = 0; 4 needs p = 1, q = 0
    holds = (p == 1, False, p * q == 0, p == 1 and q == 0)
    return tuple(i for i, h in enumerate(holds, 1) if not h)


def check(p, q):
    op = lambda x, y: p * x * y + x + y + q
    R = range(-3, 4)
    rows = (lambda x, y: op(x - 1, x + 1) == op(x, x) - 1, lambda x, y: op(x, y + 2) == op(x, y) + op(x, 2),
            lambda x, y: op(x, op(y, 2)) == op(op(x, y), 2), lambda x, y: op(x, op(x, y)) == (x + 1) * op(x, y) + x)
    return tuple(i for i, f in enumerate(rows, 1) if not all(f(x, y) for x in R for y in R))
