"""ข้อ 30 — 1 April is a Tuesday.

``check`` counts the days; d is the difference."""
PARAMS = {'d': 10}
ANSWER = 7
VARIANTS = [{'d': 22}]


def solve(d=10):
    for first in range(7):
        # weekday of day n: (first + n − 1) mod 7 with Monday 0
        a, b = (sum(n for n in range(1, 31) if (first + n - 1) % 7 == w) for w in (0, 2))
        if abs(a - b) == d:
            days = first + 30
            months = []
            for m, size in enumerate((31, 30, 31, 31, 30, 31, 30, 31), 5):
                if days % 7 == 1:
                    months.append(m)
                days += size
            return months[0] if len(months) == 1 else None


def check(d=10):
    for first in range(1, 8):
        # the first Monday is day `first`
        monday = range(first, 31, 7)
        wednesday = range((first + 1) % 7 + 1, 31, 7)
        if abs(sum(monday) - sum(wednesday)) == d:
            tuesday = first % 7 + 1
            # 1 May, 1 June and so on as days after 1 April
            start = {5: 30, 6: 61, 7: 91, 8: 122, 9: 153, 10: 183, 11: 214, 12: 244}
            good = [m for m, n in start.items() if (n + 1 - tuesday) % 7 == 0]
            return good[0] if len(good) == 1 else None
