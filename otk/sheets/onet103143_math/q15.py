"""ข้อ 15 — x rows of y people have 2x + 2y − 4 = 50 on the edge, so y = 27 − x and N = 27x − x².

The answer is the coefficient of x. ``check`` counts the edge of real rectangles."""
PARAMS = {'edge': 50}
ANSWER = 27
VARIANTS = [{'edge': 46}, {'edge': 54}]


def solve(edge=50):
    return (edge + 4) // 2


def check(edge=50):
    found = set()
    for x in range(2, edge):
        for y in range(2, edge):
            if x * y - (x - 2) * (y - 2) == edge:
                found.add((x * y + x * x) // x)
    value, = found
    return value
