"""ข้อ 11 — A cylinder is 5 balls and a cube 3 balls, so 4 balls are missing. The answer is the option number.

``check`` tests whole weights; o lists the options as numbers of balls, cubes and cylinders."""
PARAMS = {'o': ((3, 0, 0), (1, 1, 0), (0, 2, 0), (2, 0, 1), (0, 1, 1))}
ANSWER = 2
VARIANTS = [{'o': ((3, 0, 0), (0, 2, 0), (1, 1, 0), (2, 0, 1), (0, 1, 1))}]


def solve(o=((3, 0, 0), (1, 1, 0), (0, 2, 0), (2, 0, 1), (0, 1, 1))):
    # with a ball of weight 1 a cylinder is 5 and a cube 3
    return [a + 3 * b + 5 * c for a, b, c in o].index(9 - 5) + 1


def check(o=((3, 0, 0), (1, 1, 0), (0, 2, 0), (2, 0, 1), (0, 1, 1))):
    for ball in range(1, 9):
        for cube in range(1, 99):
            for cyl in range(1, 99):
                if cyl + ball == 2 * cube and 5 * ball + cube == cube + cyl:
                    ok = [k for k, (a, b, c) in enumerate(o, 1) if cyl + a * ball + b * cube + c * cyl == 3 * cube]
                    return ok[0] if len(ok) == 1 else None
    return None

