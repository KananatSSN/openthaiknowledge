"""ข้อ 10 — 1234 is not divisible by 4 and 1235 not by 2, but 1236 is divisible by 1, 2, 3 and 6.

The answer lists the options that occur in N. ``check`` goes up from 1000; low is the smallest number allowed."""
PARAMS = {'low': 1000}
ANSWER = (6,)
VARIANTS = [{'low': 1237}]


def solve(low=1000):
    n = next(1000 * a + 100 * b + 10 * c + d for a in range(1, 10) for b in range(1, 10) for c in range(1, 10) for d in range(1, 10)
             if len({a, b, c, d}) == 4 and 1000 * a + 100 * b + 10 * c + d >= low
             and all((1000 * a + 100 * b + 10 * c + d) % k == 0 for k in (a, b, c, d)))
    return tuple(k for k in (8, 6, 5, 4) if str(k) in str(n))


def check(low=1000):
    n = low
    while True:
        s = str(n)
        if '0' not in s and len(set(s)) == 4 and not any(n % int(c) for c in s):
            return tuple(k for k in (8, 6, 5, 4) if s.count(str(k)))
        n += 1
