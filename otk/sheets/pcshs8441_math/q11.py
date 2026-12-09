"""ข้อ 11 — the anti-diagonal 9 + 12 + 17 + 22 + 25 = 85 is the common sum; the row and column equations then fix X + Y − Z = 3
(X = 11) though not every blank.

The answer is X + Y − Z. ``g`` is the grid (None for blanks; Y top-left, Z end of row 2, X bottom-right). ``solve`` eliminates exact
fractions; ``check`` uses numpy's SVD to test that the null space leaves X + Y − Z fixed."""

from fractions import Fraction

PARAMS = {'g': ((None, 4, None, 39, 9), (5, None, 14, 12, None), (None, 24, 17, None, None), (9, 22, 20, None, None), (25, 12, 24, 13, None))}
ANSWER = 3
VARIANTS = [{'g': ((None, 5, None, 38, 9), (5, None, 14, 12, None), (None, 24, 17, None, None), (9, 22, 20, None, None), (25, 12, 24, 13, None))}, {'g': ((None, 4, None, 39, 9), (5, None, 13, 12, None), (None, 24, 17, None, None), (9, 22, 20, None, None), (25, 12, 24, 13, None))}, {'g': ((None, 4, None, 39, 9), (5, None, 14, 12, None), (None, 24, 17, None, None), (9, 22, 20, None, None), (25, 11, 24, 13, None))}]
NOTE = 'The equal-sum diagonal is the one whose entries are all printed (9, 12, 17, 22, 25).'


def solve(g=((None, 4, None, 39, 9), (5, None, 14, 12, None), (None, 24, 17, None, None), (9, 22, 20, None, None), (25, 12, 24, 13, None))):
    cells = [(i, j) for i in range(5) for j in range(5) if g[i][j] is None]
    idx = {c: k for k, c in enumerate(cells)}
    nv = len(cells) + 1                                     # + common sum S
    lines = [[(i, j) for j in range(5)] for i in range(5)] + [[(i, j) for i in range(5)] for j in range(5)] + [[(i, 4 - i) for i in range(5)]]
    rows = []
    for ln in lines:
        r = [Fraction(0)] * (nv + 1)
        for c in ln:
            if c in idx:
                r[idx[c]] += 1
            else:
                r[nv] -= g[c[0]][c[1]]
        r[nv - 1] = Fraction(-1)
        rows.append(r)
    # Gauss-Jordan
    piv, R = [], [r[:] for r in rows]
    k = 0
    for col in range(nv):
        p = next((i for i in range(k, len(R)) if R[i][col] != 0), None)
        if p is None:
            continue
        R[k], R[p] = R[p], R[k]
        R[k] = [v / R[k][col] for v in R[k]]
        for i in range(len(R)):
            if i != k and R[i][col] != 0:
                R[i] = [a - R[i][col] * b for a, b in zip(R[i], R[k])]
        piv.append(col)
        k += 1
    target = [Fraction(0)] * nv
    target[idx[(4, 4)]] += 1
    target[idx[(0, 0)]] += 1
    target[idx[(1, 4)]] -= 1
    # target must be a combination of the pivot rows: value = Σ coef·rhs
    val, rest = Fraction(0), target[:]
    for r_i, col in enumerate(piv):
        cf = rest[col]
        if cf:
            rest = [a - cf * b for a, b in zip(rest, R[r_i][:nv])]
            val += cf * R[r_i][nv]
    assert all(v == 0 for v in rest)
    return int(val) if val.denominator == 1 else float(val)


def check(g=((None, 4, None, 39, 9), (5, None, 14, 12, None), (None, 24, 17, None, None), (9, 22, 20, None, None), (25, 12, 24, 13, None))):
    import numpy as np
    cells = [(i, j) for i in range(5) for j in range(5) if g[i][j] is None]
    idx = {c: k for k, c in enumerate(cells)}
    nv = len(cells) + 1
    lines = [[(i, j) for j in range(5)] for i in range(5)] + [[(i, j) for i in range(5)] for j in range(5)] + [[(i, 4 - i) for i in range(5)]]
    A, b = [], []
    for ln in lines:
        r = [0.0] * nv
        for c in ln:
            if c in idx:
                r[idx[c]] += 1
        r[-1] = -1.0
        A.append(r)
        b.append(-sum(g[i][j] for i, j in ln if g[i][j] is not None))
    A, b = np.array(A), np.array(b, dtype=float)
    x = np.linalg.lstsq(A, b, rcond=None)[0]
    assert np.allclose(A @ x, b)
    t = np.zeros(nv)
    t[idx[(4, 4)]] += 1
    t[idx[(0, 0)]] += 1
    t[idx[(1, 4)]] -= 1
    _, sv, Vt = np.linalg.svd(A)
    null = Vt[np.sum(sv > 1e-9):]
    assert np.allclose(null @ t, 0)
    v = float(t @ x)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
