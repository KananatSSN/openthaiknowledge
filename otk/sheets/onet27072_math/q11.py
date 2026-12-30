"""ข้อ 11 — A′(3, −2) and B′(−1, −2) are 4 apart and C′ is at least 5 away from both, so C′ lies over the middle x = 1: 3 to the left.

``check`` tries shifts in steps of a half; c is the x of C."""
PARAMS = {'c': 4}
ANSWER = -3
VARIANTS = [{'c': 2}]


def solve(c=4):
    return (3 - 1) / 2 - c


def check(c=4):
    a, b = -complex(-3, -2).conjugate(), complex(-2, 1) * 1j
    found = []
    for k in range(-40, 41):
        p = complex(c + k / 2, 3)
        d = (abs(p - a), abs(p - b), abs(a - b))
        if any(abs(u - v) < 1e-9 for u, v in ((d[0], d[1]), (d[0], d[2]), (d[1], d[2]))):
            found.append(k / 2)
    assert len(found) == 1
    return found[0]

