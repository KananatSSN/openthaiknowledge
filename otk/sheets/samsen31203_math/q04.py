"""ข้อ 4 — the 3 in 5,031,689 is worth 50 times the 6, not 5; primes from 15 to 31 add to 17 + 19 + 23 + 29 + 31 = 119; the least
prime above 55 is 59; ห.ร.ม.(63, 91, 105, 147) = 7. Only statement 2 holds.

The answer is the true statement. ``check`` recomputes each claim by brute force."""

PARAMS = {'n': 5031689, 'lo': 15, 'hi': 31, 'above': 55, 'nums': (63, 91, 105, 147)}
ANSWER = 2
VARIANTS = [{'hi': 30}, {'above': 56}, {'nums': (63, 84, 105, 147)}]
NOTE = 'Variants change the numbers so a different set of statements holds.'


def solve(n=5031689, lo=15, hi=31, above=55, nums=(63, 91, 105, 147)):
    import math
    s = str(n)
    val = lambda d: int(d) * 10 ** (len(s) - 1 - s.index(d))
    isp = lambda p: p > 1 and all(p % q for q in range(2, int(p ** 0.5) + 1))
    sts = [val("3") == 5 * val("6"), sum(p for p in range(lo, hi + 1) if isp(p)) == 119,
           next(p for p in range(above + 1, 10 ** 4) if isp(p)) == 57, math.gcd(*nums) == 21]
    ok = [i + 1 for i, x in enumerate(sts) if x]
    return ok[0] if len(ok) == 1 else tuple(ok)


def check(n=5031689, lo=15, hi=31, above=55, nums=(63, 91, 105, 147)):
    s = str(n)
    place = {d: 10 ** (len(s) - 1 - i) for i, d in enumerate(s)}
    primes = [p for p in range(2, 10 ** 3) if all(p % q for q in range(2, p))]
    g = max(d for d in range(1, min(nums) + 1) if all(x % d == 0 for x in nums))
    sts = [3 * place["3"] == 5 * 6 * place["6"], sum(p for p in primes if lo <= p <= hi) == 119,
           min(p for p in primes if p > above) == 57, g == 21]
    ok = [i + 1 for i, x in enumerate(sts) if x]
    return ok[0] if len(ok) == 1 else tuple(ok)
