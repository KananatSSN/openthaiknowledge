"""ข้อ 17 — x₁ = 3, and y² + 3y − 18 = 0 has roots adding to −3.

``check`` tries whole numbers in both steps."""
PARAMS = {'r': (0, 5, 9)}
ANSWER = -3
VARIANTS = [{'r': (4, 2, -4)}, {'r': (11, 23, 10)}]


def solve(r=(0, 5, 9)):
    # Cramer's rule for x₁
    a, b, d = r
    det = 1 * (1 * -3 - -2 * -3) - 2 * (3 * -3 - -2 * 2) + 1 * (3 * -3 - 1 * 2)
    top = a * (1 * -3 - -2 * -3) - 2 * (b * -3 - -2 * d) + 1 * (b * -3 - 1 * d)
    return -top / det + 0


def check(r=(0, 5, 9)):
    R = range(-30, 31)
    x1, = {x for x in R for y in R for z in (r[0] - x - 2 * y,)
           if 3 * x + y - 2 * z == r[1] and 2 * x - 3 * y - 3 * z == r[2]}
    ys = [y for y in range(-60, 61) if (x1 + y) * y == 2 * x1 * 3]
    return sum(ys)
