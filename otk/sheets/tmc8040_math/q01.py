"""ข้อ 1 — 4(x − 3)² − 1 = 4x² − 24x + 35. The answer lists A, B, C.

``check`` searches whole numbers that agree at three points; c is the 35."""
PARAMS = {'c': 35}
ANSWER = (4, 3, -1)
VARIANTS = [{'c': 37}]


def solve(c=35):
    return (4, 3, c - 36)


def check(c=35):
    found = [(a, b, k) for a in range(1, 10) for b in range(-10, 11) for k in range(-10, 11)
             if all(4 * x * x - 24 * x + c == a * (x - b) ** 2 + k for x in range(-2, 3))]
    assert len(found) == 1
    return found[0]
