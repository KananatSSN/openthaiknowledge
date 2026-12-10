"""ข้อ 12 — each school day puts 5 + 2 = 7 baht in the box, so 21 baht is 3 days.

The answer is total ÷ (own + mother's). ``check`` saves day by day."""

PARAMS = {'own': 5, 'extra': 2, 'total': 21}
ANSWER = 3
VARIANTS = [{'total': 35}, {'extra': 2, 'total': 28}, {'own': 4, 'extra': 1, 'total': 20}]


def solve(own=5, extra=2, total=21):
    q, r = divmod(total, own + extra)
    return q if r == 0 else None


def check(own=5, extra=2, total=21):
    t, d = 0, 0
    while t < total:
        t += own + extra
        d += 1
    return d if t == total else None
