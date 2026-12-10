"""ข้อ 1 — 49 = 7², 81 = 9² and 51 = 3 × 17 are not prime; 13, 37, 61, 83 are all prime (option 2).

The answer is the option whose numbers are all prime. ``solve`` tries divisors up to the square root; ``check`` uses a sieve."""

PARAMS = {'opts': ((11, 29, 49, 97), (13, 37, 61, 83), (19, 31, 47, 81), (23, 51, 67, 89))}
ANSWER = 2
VARIANTS = [{'opts': ((11, 29, 53, 97), (13, 37, 61, 87))}, {'opts': ((19, 31, 47, 83), (23, 51, 67, 89))}, {'opts': ((15, 37), (23, 41), (21, 39))}]


def solve(opts=((11, 29, 49, 97), (13, 37, 61, 83), (19, 31, 47, 81), (23, 51, 67, 89))):
    isp = lambda n: n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))
    ok = [i + 1 for i, o in enumerate(opts) if all(isp(x) for x in o)]
    return ok[0] if len(ok) == 1 else tuple(ok)


def check(opts=((11, 29, 49, 97), (13, 37, 61, 83), (19, 31, 47, 81), (23, 51, 67, 89))):
    N = max(max(o) for o in opts) + 1
    sieve = [False, False] + [True] * (N - 2)
    for p in range(2, N):
        if sieve[p]:
            for m in range(p * p, N, p):
                sieve[m] = False
    ok = [i + 1 for i, o in enumerate(opts) if all(sieve[x] for x in o)]
    return ok[0] if len(ok) == 1 else tuple(ok)
