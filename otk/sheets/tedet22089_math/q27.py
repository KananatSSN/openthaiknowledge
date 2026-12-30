"""ข้อ 27 — 42 faces are 168 cm², and 6 layers have 156 faces.

``check`` counts the outer faces of the cubes; s is the given surface."""
PARAMS = {'s': 168}
ANSWER = 624
VARIANTS = [{'s': 378}]


def solve(s=168):
    return s // (2 * 9 + 4 * 6) * (2 * 36 + 4 * 21)


def check(s=168):
    def faces(n):
        body = {(x, y, z) for z in range(n) for x in range(z, n) for y in range(z, n)}
        near = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
        return sum((x + i, y + j, z + k) not in body for x, y, z in body for i, j, k in near)


    return s / faces(3) * faces(6)

