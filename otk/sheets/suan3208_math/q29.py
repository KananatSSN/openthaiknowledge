"""ข้อ 29 — figure n holds n² small triangles: 100, 225, 324 and 400, so only figure 18 (324) is right (option 3).

The answer is the true statement. ``check`` counts rows of triangles (1, 3, 5, …)."""

PARAMS = {'claims': ((10, 121), (15, 256), (18, 324), (20, 441))}
ANSWER = 3
VARIANTS = [{'claims': ((10, 100), (15, 256))}, {'claims': ((4, 16), (5, 25))}, {'claims': ((3, 10),)}]


def solve(claims=((10, 121), (15, 256), (18, 324), (20, 441))):
    sts = [n * n == c for n, c in claims]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(claims=((10, 121), (15, 256), (18, 324), (20, 441))):
    sts = [sum(2 * k - 1 for k in range(1, n + 1)) == c for n, c in claims]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
