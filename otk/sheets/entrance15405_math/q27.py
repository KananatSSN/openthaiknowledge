"""ข้อ 27 — BC is parallel to the X axis, so B is (−3, −2): the base is 7 and the height 6, whatever the x of A.

``check`` uses the shoelace rule for several places of A."""
PARAMS = {'top': 4}
ANSWER = 21
VARIANTS = [{'top': 2}]


def solve(top=4):
    return (4 + 3) * (top + 2) / 2


def check(top=4):
    S = set()
    for a in (-2, 0, 1, 5):
        P = ((a, top), (-3, -2), (4, -2))
        S.add(abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2)
    return S.pop() if len(S) == 1 else None
