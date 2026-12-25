"""ข้อ 10 — B lies inside the unit circle, so A and B have nothing in common, and neither do B and C. A ∩ C = C is not empty: 4 is wrong.

``e`` is the 1 on the right of B. The answer lists the wrong choices. ``check`` tests points in steps of 0.05."""
PARAMS = {'e': 1}
ANSWER = (4,)
VARIANTS = [{'e': 4}, {'e': 9}, {'e': 16}]


def solve(e):
    ab, bc = e > 4, e > 9                                 # the half axes of B are √e/2 and √e/3
    return tuple(i for i, w in enumerate((ab, bc, ab or bc, True), 1) if w)


def check(e):
    P = [(i, j) for i in range(-80, 81) for j in range(-80, 81)]
    A = {(i, j) for i, j in P if i * i + j * j > 400}
    B = {(i, j) for i, j in P if 4 * i * i + 9 * j * j < 400 * e}
    C = {(i, j) for i, j in P if j * j - i * i > 400}
    right = (A - B == A, B - C == B, not B & (A | C), not A & (B | C))
    return tuple(i for i, r in enumerate(right, 1) if not r)
