"""ข้อ 4 — (x − 66)(y − 68) = 1 + 66·68 = 4489 = 67²; the pair (4489, 1) gives x + y = 4490 + 134 = 4624, the largest |x + y|.

The answer is max |x + y| for 1 + bx + cy = xy (b = 68, c = 66). ``check`` tries x."""

PARAMS = {'b': 68, 'c': 66}
ANSWER = 4624
VARIANTS = [{'b': 10, 'c': 12}, {'b': 20}, {'c': 30, 'b': 4}]


def solve(b=68, c=66):
    N = 1 + b * c
    best = 0
    for d in range(1, N + 1):
        if N % d == 0:
            for sg in (1, -1):
                best = max(best, abs(sg * d + sg * (N // d) + b + c))
    return best


def check(b=68, c=66):
    best = 0
    N = 1 + b * c
    for x in range(-2 * N - 200, 2 * N + 200):
        if x != c and (1 + b * x) % (x - c) == 0:
            y = (1 + b * x) // (x - c)
            if 1 + b * x + c * y == x * y:
                best = max(best, abs(x + y))
    return best
