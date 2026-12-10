"""ข้อ 1 — 87 = 3 × 29, so only the set 79, 83, 87 is not all prime (option 4).

The answer is the option that is not all prime. ``check`` uses a sieve."""

PARAMS = {'sets': ((41, 43, 47), (53, 59, 61), (67, 71, 73), (79, 83, 87))}
ANSWER = 4
VARIANTS = [{'sets': ((41, 43, 49), (53, 59, 61))}, {'sets': ((11, 13), (17, 19), (21, 23))}, {'sets': ((2, 3), (91, 97), (5, 7))}]


def solve(sets=((41, 43, 47), (53, 59, 61), (67, 71, 73), (79, 83, 87))):
    isp = lambda n: n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))
    sts = [not all(isp(x) for x in s) for s in sets]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(sets=((41, 43, 47), (53, 59, 61), (67, 71, 73), (79, 83, 87))):
    N = max(max(s) for s in sets) + 1
    sv = [False, False] + [True] * (N - 2)
    for p in range(2, N):
        if sv[p]:
            for m in range(p * p, N, p):
                sv[m] = False
    sts = [any(not sv[x] for x in s) for s in sets]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
