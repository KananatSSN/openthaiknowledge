"""ข้อ 24 — The star has more than two triangles, and there are stripes. The answer is the option number.

``check`` strikes out the flags that miss a condition; o lists triangles, symmetry and quadrilaterals."""
PARAMS = {'o': ((4, True, 0), (1, True, 2), (0, True, 2), (8, True, 5), (0, True, 4))}
ANSWER = 4
VARIANTS = [{'o': ((4, True, 0), (8, True, 5), (0, True, 2), (1, True, 2), (0, True, 4))}]


def solve(o=((4, True, 0), (1, True, 2), (0, True, 2), (8, True, 5), (0, True, 4))):
    return next(k for k, (t, s, r) in enumerate(o, 1) if t > 2 and s and r > 2)


def check(o=((4, True, 0), (1, True, 2), (0, True, 2), (8, True, 5), (0, True, 4))):
    left = set(range(1, 6))
    left -= {k for k, w in enumerate(o, 1) if w[0] <= 2}
    left -= {k for k, w in enumerate(o, 1) if not w[1]}
    left -= {k for k, w in enumerate(o, 1) if w[2] <= 2}
    return left.pop() if len(left) == 1 else None

