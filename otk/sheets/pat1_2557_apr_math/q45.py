"""ข้อ 45 — (ข) with a = b + d gives c(b + d) = (d − 2b)(d + b), so c = d − 2b; then (ค) becomes (b − 1)(c − 3) = 5. (b, c) = (2, 8) or
(6, 4) give the sums 408 and 792 (in some order): 384.

The 2 of (ค) is ``k``. ``check`` tries all b and c in range."""
PARAMS = {'k': 2}
ANSWER = 384
VARIANTS = [{'k': 1}, {'k': 4}, {'k': 6}]


def solve(k):
    n = k + 3
    sums = []
    for u in range(1, n + 1):
        if n % u == 0:
            b, c = u + 1, n // u + 3
            d = c + 2 * b
            sums.append((b + d) ** 2 + b * b + c * c + d * d)
    return max(sums) - min(sums)


def check(k):
    sums = set()
    for b in range(1, 80):
        for c in range(1, 80):
            for d in range(1, 160):
                a = b + d
                if k + c * d == a * (c - 1) and (a + b + c + d) * b == (a - c) * d:
                    sums.add(a * a + b * b + c * c + d * d)
    return max(sums) - min(sums)
