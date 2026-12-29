"""ข้อ 58 — n³ + 1 ≡ −7 (mod n + 2), so n + 2 divides 7, n = 5 only, and x + y = 10.

(n³ + c)/(n + 2). ``check`` tries n up to 2000."""

PARAMS = {'c': 1}
ANSWER = 10
VARIANTS = [{'c': 2}, {'c': -7}, {'c': 20}]


def solve(c=1):
    k = abs(c - 8)
    ns = [d - 2 for d in range(3, k + 1) if k % d == 0]
    return ns[0] + ns[-1]


def check(c=1):
    ns = [n for n in range(1, 2000) if (n ** 3 + c) % (n + 2) == 0]
    return min(ns) + max(ns)
