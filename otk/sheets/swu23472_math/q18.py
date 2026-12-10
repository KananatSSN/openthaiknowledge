"""ข้อ 18 — row 2 gives the centre 21 − 9 − 5 = 7; the diagonal from 4 gives the top-right 10; row 1 gives 3; column 2 gives A = 11.

The answer is A. ``check`` fills the square by solving every line with numpy."""

PARAMS = {'s': 21, 'known': ((0, 0, 8), (1, 0, 9), (1, 2, 5), (2, 0, 4))}
ANSWER = 11
VARIANTS = [{'s': 24, 'known': ((0, 0, 9), (1, 0, 10), (1, 2, 6), (2, 0, 5))}, {'s': 18, 'known': ((0, 0, 7), (1, 0, 8), (1, 2, 4), (2, 0, 3))}, {'s': 15, 'known': ((0, 0, 2), (1, 0, 9), (1, 2, 1), (2, 0, 4))}]


def solve(s=21, known=((0, 0, 8), (1, 0, 9), (1, 2, 5), (2, 0, 4))):
    g = {(i, j): v for i, j, v in known}
    g[(1, 1)] = s - g[(1, 0)] - g[(1, 2)]
    g[(0, 2)] = s - g[(2, 0)] - g[(1, 1)]
    g[(0, 1)] = s - g[(0, 0)] - g[(0, 2)]
    return s - g[(0, 1)] - g[(1, 1)]


def check(s=21, known=((0, 0, 8), (1, 0, 9), (1, 2, 5), (2, 0, 4))):
    import numpy as np
    cells = [(i, j) for i in range(3) for j in range(3)]
    lines = [[(i, j) for j in range(3)] for i in range(3)] + [[(i, j) for i in range(3)] for j in range(3)] + \
        [[(i, i) for i in range(3)], [(i, 2 - i) for i in range(3)]]
    A, b = [], []
    for ln in lines:
        A.append([1.0 if c in ln else 0.0 for c in cells])
        b.append(float(s))
    for i, j, v in known:
        A.append([1.0 if c == (i, j) else 0.0 for c in cells])
        b.append(float(v))
    x = np.linalg.lstsq(np.array(A), np.array(b), rcond=None)[0]
    assert np.allclose(np.array(A) @ x, b)
    return int(round(x[cells.index((2, 1))]))
