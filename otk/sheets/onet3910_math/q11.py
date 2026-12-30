"""ข้อ 11 — A pyramid has one base and one triangle for each side of the base. The answer is the option number.

``check`` counts the pieces; nets are the options as (corners of the bases, number of bases, triangles)."""
PARAMS = {'nets': ((6, 2, 0), (5, 2, 0), (6, 2, 0), (6, 1, 6))}
ANSWER = 4
VARIANTS = [{'nets': ((6, 2, 0), (5, 1, 5), (6, 2, 0), (5, 2, 0))}]


def solve(nets=((6, 2, 0), (5, 2, 0), (6, 2, 0), (6, 1, 6))):
    return next(k for k, (n, b, t) in enumerate(nets, 1) if b == 1 and t == n)


def check(nets=((6, 2, 0), (5, 2, 0), (6, 2, 0), (6, 1, 6))):
    good = []
    for k, (n, b, t) in enumerate(nets, 1):
        faces = b + (t or n)
        edges = (n * b + 3 * t + (0 if t else 4 * n)) // 2
        # Euler: corners = edges - faces + 2; a pyramid has as many corners as faces
        if edges - faces + 2 == faces and t:
            good.append(k)
    return good[0]

