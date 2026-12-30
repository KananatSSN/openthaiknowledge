"""ข้อ 8 — Both speeds are constant and the second is larger. The answer is the option number.

``check`` compares the speeds along each graph; o lists the graphs as speeds at equal times."""
PARAMS = {'o': ((0, 1, 2, 5, 8), (0, 4, 8, 9, 10), (2, 2, 2, 5, 8), (0, 5, 7, 8, 8.5), (3, 3, 3, 6, 6))}
ANSWER = 5
VARIANTS = [{'o': ((0, 1, 2, 5, 8), (3, 3, 3, 6, 6), (2, 2, 2, 5, 8), (0, 5, 7, 8, 8.5), (0, 4, 8, 9, 10))}]


def solve(o=((0, 1, 2, 5, 8), (0, 4, 8, 9, 10), (2, 2, 2, 5, 8), (0, 5, 7, 8, 8.5), (3, 3, 3, 6, 6))):
    return next(k for k, v in enumerate(o, 1) if len(set(v)) == 2 and list(v) == sorted(v))


def check(o=((0, 1, 2, 5, 8), (0, 4, 8, 9, 10), (2, 2, 2, 5, 8), (0, 5, 7, 8, 8.5), (3, 3, 3, 6, 6))):
    ok = []
    for k, v in enumerate(o, 1):
        jumps = [b - a for a, b in zip(v, v[1:]) if b != a]
        if len(jumps) == 1 and jumps[0] > 0 and v[0] > 0:
            ok.append(k)
    return ok[0] if len(ok) == 1 else None

