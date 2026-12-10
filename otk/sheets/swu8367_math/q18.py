"""ชุดเสริม ข้อ 7 — up to 49 the primes add to 328 (not 327), the multiples of 6 to 216, the factors of 48 to 124 and the multiples of 5 to
225: only statement 3 holds.

The answer is the true statement. ``check`` uses a sieve and lists."""

PARAMS = {'n': 49}
ANSWER = 3
VARIANTS = [{'n': 50}, {'n': 47}, {'n': 59}]


def solve(n=49):
    isp = lambda k: k > 1 and all(k % q for q in range(2, int(k ** 0.5) + 1))
    sts = [sum(k for k in range(1, n + 1) if isp(k)) == 327, sum(range(6, n + 1, 6)) == 210,
           sum(d for d in range(1, n + 1) if 48 % d == 0) == 124, sum(range(5, n + 1, 5)) == 220]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(n=49):
    sieve = [False, False] + [True] * (n - 1)
    for p in range(2, n + 1):
        if sieve[p]:
            for m in range(p * p, n + 1, p):
                sieve[m] = False
    nums = range(1, n + 1)
    sts = [sum(k for k in nums if sieve[k]) == 327, sum(k for k in nums if k % 6 == 0) == 210,
           sum(k for k in nums if 48 % k == 0) == 124, sum(k for k in nums if k % 5 == 0) == 220]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
