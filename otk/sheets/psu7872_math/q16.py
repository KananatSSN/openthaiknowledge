"""ข้อ 16 — the surfaces add to 154 + 30 + (3 + √3/2), less twice each glued face (9 and √3/4): 169 cm² (the triangle cancels).

The answer is the painted area. ``solve`` uses the formula; ``check`` lists the faces of each block and removes the glued ones."""

PARAMS = {'big': (7, 2), 'mid': (3, 1), 'tri': (1, 1)}
ANSWER = 169.0
VARIANTS = [{'big': (8, 3)}, {'mid': (4, 2)}, {'tri': (2, 1)}]
TOL = 1e-9


def solve(big=(7, 2), mid=(3, 1), tri=(1, 1)):
    (s1, h1), (s2, h2), (s3, h3) = big, mid, tri
    return (2 * s1 * s1 + 4 * s1 * h1) + (2 * s2 * s2 + 4 * s2 * h2) - 2 * s2 * s2 + 3 * s3 * h3


def check(big=(7, 2), mid=(3, 1), tri=(1, 1)):
    import math
    (s1, h1), (s2, h2), (s3, h3) = big, mid, tri
    tri_area = math.sqrt(3) / 4 * s3 * s3
    faces = [s1 * s1, s1 * s1] + [s1 * h1] * 4 + [s2 * s2, s2 * s2] + [s2 * h2] * 4 + [tri_area, tri_area] + [s3 * h3] * 3
    glued = [s2 * s2, s2 * s2, tri_area, tri_area]
    return sum(faces) - sum(glued)
