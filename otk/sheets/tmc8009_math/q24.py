"""ข้อ 24 — The digit sum 42 is divisible by 3, so the numbers must be odd. The digits lack 3 from 99999: 24 numbers with the last digit 9 or 7
hold 60 + 12 = 72 nines.

``check`` lists the numbers; s is the 42."""
PARAMS = {'s': 42}
ANSWER = 72
VARIANTS = [{'s': 43}]


def solve(s=42):
    miss = 45 - s
    r, total = range(miss + 1), 0
    for a in r:
        for b in r:
            for c in r:
                for d in r:
                    e = miss - a - b - c - d
                    if e >= 0 and (s % 3 or e % 2 == 0):    # the last digit 9 − e is odd for even e
                        total += (a, b, c, d, e).count(0)
    return total


def check(s=42):
    return sum(str(n).count('9') for n in range(10000, 100000) if n % 6 and sum(map(int, str(n))) == s)

