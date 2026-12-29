"""ข้อ 7 — LM is parallel to NO at distance √2 and NO = √2, so the area is always 1.

``check`` takes several positions of T."""
PARAMS = {'s': 2}
ANSWER = 1
VARIANTS = [{'s': 4}]


def solve(s=2):
    return s * s / 4


def check(s=2):
    h = s / 2
    areas = set()
    for k in range(9):
        t = k / 8
        T, N, P = (h * t, h * (1 - t)), (s, h), (h, s)
        areas.add(abs((N[0] - T[0]) * (P[1] - T[1]) - (P[0] - T[0]) * (N[1] - T[1])) / 2)
    assert max(areas) - min(areas) < 1e-12
    return areas.pop()
