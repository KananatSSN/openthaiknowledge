"""ข้อ 6 — saving every month from June 2555 to December 2564, counting both end months, is 115 months = 9 years 7 months (option 2).

The answer is (years, months), counting the first and last months both. ``check`` walks month by month."""

PARAMS = {'start': (2555, 6), 'end': (2564, 12)}
ANSWER = (9, 7)
VARIANTS = [{'start': (2556, 3)}, {'end': (2564, 4)}, {'start': (2560, 11), 'end': (2563, 2)}]


def solve(start=(2555, 6), end=(2564, 12)):
    m = (end[0] - start[0]) * 12 + end[1] - start[1] + 1
    return divmod(m, 12)


def check(start=(2555, 6), end=(2564, 12)):
    y, mo, k = start[0], start[1], 0
    while (y, mo) <= end:
        k += 1
        mo += 1
        if mo == 13:
            y, mo = y + 1, 1
    return (k // 12, k % 12)
