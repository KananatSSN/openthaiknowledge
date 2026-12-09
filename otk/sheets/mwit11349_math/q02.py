"""ข้อ 2 — three consecutive even numbers with a six-digit product that starts and ends with 2: 64·66·68 = 287232, sum 198.

The answer is the sum. ``solve`` narrows the middle number by the cube root of the product's range; ``check`` tries every even start.
"""

PARAMS = {"first": 2, "last": 2, "digits": 6}
ANSWER = 198
VARIANTS = [{"first": 1, "last": 0}, {"first": 4, "last": 0, "digits": 5}, {"first": 3}]


def _ok(p, first, last, digits):
    s = str(p)
    return len(s) == digits and s[0] == str(first) and s[-1] == str(last)


def solve(first=2, last=2, digits=6):
    lo, hi = first * 10 ** (digits - 1), (first + 1) * 10 ** (digits - 1)
    m = int(round(lo ** (1 / 3)))
    m -= m % 2
    hits = [3 * k for k in range(max(m - 10, 2), int(hi ** (1 / 3)) + 4, 2) if _ok((k - 2) * k * (k + 2), first, last, digits)]
    return hits[0] if len(hits) == 1 else None


def check(first=2, last=2, digits=6):
    hits = [3 * (a + 2) for a in range(2, 1000, 2) if _ok(a * (a + 2) * (a + 4), first, last, digits)]
    return hits[0] if len(hits) == 1 else None
