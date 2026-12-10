"""ข้อ 22 — statement 1 fails when ab = 0, statement 3 fails for c < 0, statement 2 is the triangle inequality: one true statement.

The answer is the count. ``solve`` tests the known counterexamples and the inequality on a grid; ``check`` searches a grid for
counterexamples to each."""

PARAMS = {'lim': 6}
ANSWER = 1
VARIANTS = [{'lim': 4}, {'lim': 8}, {'lim': 10}]
NOTE = 'The statements are about all real numbers; the parameter only sizes the search grid.'


def solve(lim=6):
    s1 = not (abs(0 * 3) == 0 * 3 and not (0 * 3 > 0))
    s2 = all(abs(a + b) <= abs(a) + abs(b) for a in range(-lim, lim + 1) for b in range(-lim, a))
    s3 = not (1 < 2 and not (1 * -1 < 2 * -1))
    return int(s1) + int(s2) + int(s3)


def check(lim=6):
    R = [x / 2 for x in range(-2 * lim, 2 * lim + 1)]
    s1 = all(a * b > 0 for a in R for b in R if abs(a * b) == a * b)
    s2 = all(abs(a + b) <= abs(a) + abs(b) for a in R for b in R if a > b)
    s3 = all(a * c < b * c <= abs(b * c) for a in R for b in R for c in R if a < b and c != 0)
    return int(s1) + int(s2) + int(s3)
