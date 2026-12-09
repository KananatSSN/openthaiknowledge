"""ข้อ 29 — the least N with N³ ending in 33 is 77 (77³ = 456533): digit sum 14.

The answer is N's digit sum. ``solve`` builds N's last digits one at a time; ``check`` tries every N."""

PARAMS = {'end': 33}
ANSWER = 14
VARIANTS = [{'end': 11}, {'end': 99}, {'end': 7}]


def solve(end=33):
    ok = [d for d in range(10) if d ** 3 % 10 == end % 10]
    best = None
    for u in ok:
        for t in range(10):
            n = 10 * t + u
            if n ** 3 % 100 == end and n > 0:
                best = n if best is None else min(best, n)
    return sum(int(c) for c in str(best))


def check(end=33):
    n = next(n for n in range(1, 10 ** 6) if n ** 3 % 100 == end)
    return sum(int(c) for c in str(n))
