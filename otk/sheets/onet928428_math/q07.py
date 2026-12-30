"""ข้อ 7 — Only the inner 1 × 2 cubes of the front and the back have one red face: 4.

``check`` counts the faces cube by cube; h is the height."""
PARAMS = {'h': 4}
ANSWER = 4
VARIANTS = [{'h': 5}]


def solve(h=4):
    return 2 * (3 - 2) * (h - 2)


def check(h=4):
    count = 0
    for x in range(3):
        for y in range(2):
            for z in range(h):
                count += sum((x == 0, x == 2, y == 0, y == 1, z == 0, z == h - 1)) == 1
    return count

