"""ข้อ 13 — (ก) the arrows lead back to the start; (ข) fails when the angle at A is obtuse.

``acute`` limits the triangle to acute ones. The answer lists the statements that always hold. ``check`` tries triangles
on a grid of points."""
PARAMS = {'acute': False}
ANSWER = 'ก'
VARIANTS = [{'acute': True}]


def solve(acute=False):
    # BC² = CA² + AB² − 2·CA·AB·cos A, so (ข) says cos A ≥ 0
    return 'ก, ข' if acute else 'ก'


def check(acute=False):
    A, first, second = (0, 0), True, True
    for bx in range(1, 5):
        for cx in range(-4, 5):
            for cy in range(1, 5):
                B, C = (bx, 0), (cx, cy)
                ab, bc, ca = [(q[0] - p[0], q[1] - p[1]) for p, q in ((A, B), (B, C), (C, A))]
                s = sorted(v[0] ** 2 + v[1] ** 2 for v in (ab, bc, ca))
                if acute and s[0] + s[1] <= s[2]:
                    continue
                first = first and (ab[0] + bc[0] + ca[0], ab[1] + bc[1] + ca[1]) == (0, 0)
                second = second and bc[0] ** 2 + bc[1] ** 2 <= ca[0] ** 2 + ca[1] ** 2 + ab[0] ** 2 + ab[1] ** 2
    return ', '.join(n for n, t in (('ก', first), ('ข', second)) if t) or 'ไม่มี'
