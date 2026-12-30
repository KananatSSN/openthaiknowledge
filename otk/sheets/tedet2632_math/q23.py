"""ข้อ 23 — The unfolded part is a square with the side 3 cm.

``check`` unfolds the triangle; w is the 3 cm."""
PARAMS = {'w': 3}
ANSWER = 12
VARIANTS = [{'w': 4}]


def solve(w=3):
    return 4 * w


def check(w=3):
    fold = [(0, 0), (w, w)]                      # the crease
    flap = (0, w)
    back = (flap[1], flap[0])                    # mirrored in the crease
    corners = [fold[0], back, fold[1], flap]
    return sum(abs(corners[i][0] - corners[i - 1][0]) + abs(corners[i][1] - corners[i - 1][1]) for i in range(4))

