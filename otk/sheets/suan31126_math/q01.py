"""ข้อ 1 — 221 = 13 × 17, 817 = 19 × 43 and 1081 = 23 × 47; 397 is prime (option 2).

The answer is the prime option. ``check`` uses a sieve."""

PARAMS = {'opts': (221, 397, 817, 1081)}
ANSWER = 2
VARIANTS = [{'opts': (221, 401, 817)}, {'opts': (143, 187, 211)}, {'opts': (91, 97, 119)}]


def solve(opts=(221, 397, 817, 1081)):
    isp = lambda n: n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))
    ok = [i + 1 for i, o in enumerate(opts) if isp(o)]
    return ok[0] if len(ok) == 1 else tuple(ok)


def check(opts=(221, 397, 817, 1081)):
    N = max(opts) + 1
    sv = [False, False] + [True] * (N - 2)
    for p in range(2, N):
        if sv[p]:
            for m in range(p * p, N, p):
                sv[m] = False
    ok = [i + 1 for i, o in enumerate(opts) if sv[o]]
    return ok[0] if len(ok) == 1 else tuple(ok)
