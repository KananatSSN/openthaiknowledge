"""ข้อ 9 — a < 0 < b: y = abx² − ax has its second root 1/b on the right. The answer is the option number.

``check`` computes the features of the graphs; s is the sign of a."""
PARAMS = {'s': -1}
ANSWER = 4
VARIANTS = [{'s': 1}]


def solve(s=-1):
    return 4 if s < 0 else None


def check(s=-1):
    wrong = set()
    for a, b in ((2 * s, 3), (5 * s, 1), (s, 4)):
        eq = ((a, b, 0), (b - a, 0, b), (b, a, 0), (a * b, -a, 0), (a, b, -a * b))
        fig = ((-1, 1, 0), (1, 0, 1), (1, 1, 0), (-1, -1, 0), (-1, 1, 1))     # opening, side of the vertex, height on the y axis
        bad = []
        for k, ((p, r, c), f) in enumerate(zip(eq, fig), 1):
            x = -r / (2 * p) if p else 0
            if ((p > 0) - (p < 0), (x > 0) - (x < 0), (c > 0) - (c < 0)) != f:
                bad.append(k)
        wrong.add(bad[0] if len(bad) == 1 else None)
    return wrong.pop() if len(wrong) == 1 else None

