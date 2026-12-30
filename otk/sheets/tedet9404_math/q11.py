"""ข้อ 11 — Two pairs that make a straight angle.

``check`` tries slopes of the lines; n is the number of such pairs."""
PARAMS = {'n': 2}
ANSWER = 360
VARIANTS = [{'n': 1}]


def solve(n=2):
    return 180 * n


def check(n=2):
    sums = set()
    for slope in range(5, 180, 5):
        a, d = 180 - slope, slope
        b, c = slope, 180 - slope
        sums.add(a + d if n == 1 else a + b + c + d)
    assert len(sums) == 1
    return sums.pop()

