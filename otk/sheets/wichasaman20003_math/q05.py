"""ข้อ 5 — det[a 2 −2; 1 1 −1; 2 1 2] = 3a − 6, so there is exactly one solution for every a except 2: (−∞, 2) ∪ (2, ∞).

The answer is the excluded value of a. ``solve`` expands the determinant symbolically (linear in a);
``check`` row-reduces the system for many a and reports the one that fails."""

from fractions import Fraction

PARAMS = {'rows': ((None, 2, -2), (1, 1, -1), (2, 1, 2))}
ANSWER = 2
VARIANTS = [{'rows': ((None, 1, 0), (1, 2, 1), (0, 1, 3))}, {'rows': ((None, 3, 1), (2, 1, 1), (1, 0, 4))},
            {'rows': ((None, -1, 2), (3, 0, 1), (1, 1, 1))}]


def _det(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def _fill(rows, a):
    return [[a if v is None else Fraction(v) for v in r] for r in rows]


def solve(rows=PARAMS['rows']):
    d0, d1 = _det(_fill(rows, 0)), _det(_fill(rows, 1))   # det = d0 + (d1 − d0)a
    return -d0 / (d1 - d0)


def check(rows=PARAMS['rows']):
    bad = []
    for a in {Fraction(k, q) for q in range(1, 7) for k in range(-60, 61)}:
        m = _fill(rows, a)
        rank = 0
        for col in range(3):
            piv = next((r for r in range(rank, 3) if m[r][col] != 0), None)
            if piv is None:
                continue
            m[rank], m[piv] = m[piv], m[rank]
            for r in range(3):
                if r != rank and m[r][col]:
                    f = m[r][col] / m[rank][col]
                    m[r] = [x - f * y for x, y in zip(m[r], m[rank])]
            rank += 1
        if rank < 3:
            bad.append(a)
    return bad[0] if len(bad) == 1 else None
