"""ข้อ 21 — 5 × 5 outfits less the 5 single-colour ones: 20 days from Monday 25 December 2566 ends on Saturday 13 January 2567
(option 2).

The answer is the option. ``opts`` are the choices as days after the start. ``check`` lists the outfits and counts the days."""

PARAMS = {'n': 5, 'opts': (18, 19, 20, 21)}
ANSWER = 2
VARIANTS = [{'n': 4, 'opts': (10, 11, 12, 13)}, {'n': 6, 'opts': (28, 29, 30, 31)}, {'n': 5, 'opts': (19, 18, 17, 20)}]


def solve(n=5, opts=(18, 19, 20, 21)):
    days = n * n - n
    return opts.index(days - 1) + 1 if days - 1 in opts else None


def check(n=5, opts=(18, 19, 20, 21)):
    outfits = [(a, b) for a in range(n) for b in range(n) if a != b]
    last = len(outfits) - 1                         # day 0 is the start
    return opts.index(last) + 1 if last in opts else None
