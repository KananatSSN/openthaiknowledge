"""ข้อ 14 — The mirror image of (1, 2) in the x-axis is (1, −2). The answer is the option number.

``check`` moves the points as complex numbers; x is the first coordinate given in option 1."""
PARAMS = {'x': -1}
ANSWER = 1
VARIANTS = [{'x': 1}]


def solve(x=-1):
    bad = [k for k, (p, r) in enumerate((((1, -2), (x, -2)), ((-3, 3), (-3, 3)), ((3 + 3, 3 - 2), (6, 1)), ((2 + 3, 4 - 2), (5, 2))), 1) if p != r]
    return bad[0] if bad else None


def check(x=-1):
    ok = ((1 + 2j).conjugate() == x - 2j, -(3 + 3j).conjugate() == -3 + 3j, 3 + 3j + 3 - 2j == 6 + 1j, 2 + 4j + 3 - 2j == 5 + 2j)
    return next((k for k, v in enumerate(ok, 1) if not v), None)

