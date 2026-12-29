"""ข้อ 31 — The powers are [[1, n], [0, 1]], all different, and ±I, only two.

``check`` counts different powers up to the 60th."""
PARAMS = {'corner': 1}                          # [[1, corner], [0, 1]]
ANSWER = '3'
VARIANTS = [{'corner': 0}]


def solve(corner=1):
    return '3' if corner else '1'


def check(corner=1):
    def finite(m):
        p, seen = (1, 0, 0, 1), set()
        for _ in range(60):
            p = (p[0] * m[0] + p[1] * m[2], p[0] * m[1] + p[1] * m[3], p[2] * m[0] + p[3] * m[2], p[2] * m[1] + p[3] * m[3])
            seen.add(p)
        return len(seen) < 60
    return {(True, True): '1', (True, False): '2', (False, True): '3', (False, False): '4'}[
        finite((1, corner, 0, 1)), finite((-1, 0, 0, -1))]
