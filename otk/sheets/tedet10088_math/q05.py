"""ข้อ 5 — ab < 0, the axis x = 1/(2a) lies on the right and −a + b < 0. The answer is the option number.

``check`` computes the graphs for several lines; s is the sign of b."""
PARAMS = {'s': -1}
ANSWER = 4
VARIANTS = [{'s': 1}]


def solve(s=-1):
    return 4 if s < 0 else None


def check(s=-1):
    kinds = {(1, 3, -1): 1, (1, 4, -1): 2, (-1, 1, 1): 3, (-1, 1, -1): 4, (-1, 2, -1): 5}
    out = set()
    for a in (0.1, 0.15, 0.2):
        for b in (5 * s, 7 * s):
            A, B, C = a * b, -b, b - a
            x = -B / (2 * A)
            y = A * x * x + B * x + C
            quad = (1 if y > 0 else 4) if x > 0 else (2 if y > 0 else 3)
            up = 1 if A > 0 else -1
            out.add(kinds.get((up, quad, 1 if C > 0 else -1)))
    return out.pop() if len(out) == 1 else None

