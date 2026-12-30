"""ข้อ 26 — The smallest cube touches both others: 336 − 2(16 + 4 + 4).

``check`` places the cubes in every way on a grid; s is the side 2 of the smallest cube."""
PARAMS = {'s': 2}
ANSWER = 288
VARIANTS = [{'s': 1}]


def solve(s=2):
    return 6 * (36 + 16 + s * s) - 2 * (16 + 2 * s * s)


def check(s=2):
    def touch(p, a, r, b):
        # the common area of two cubes with the corners p, r and the sides a, b; None when they overlap
        gap = [min(p[i] + a, r[i] + b) - max(p[i], r[i]) for i in range(3)]
        if min(gap) > 0:
            return None
        flat = [g for g in gap if g > 0]
        return flat[0] * flat[1] if len(flat) == 2 and 0 in gap else 0
    big = (0, 0, 0)
    best = 0
    for y, z in ((0, 0), (1, 1), (2, 2)):
        mid = (6, y, z)
        for x in range(-s, 11):
            for v in range(-s, 7):
                for w in range(-s, 7):
                    one, two = touch((x, v, w), s, big, 6), touch((x, v, w), s, mid, 4)
                    if one is not None and two is not None:
                        best = max(best, one + two)
    return 6 * (36 + 16 + s * s) - 2 * (touch(big, 6, mid, 4) + best)

