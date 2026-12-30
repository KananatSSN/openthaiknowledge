"""ข้อ 29 — 12 + 1 + 2 + 3, 3 + 4 + 5 + 6 and 5 + 6 + 7.

``check`` lets the clock run minute by minute; c is the number of calls."""
PARAMS = {'c': 18}
ANSWER = 3
VARIANTS = [{'c': 12}]


def solve(c=18):
    count = 0
    for first in range(8, 21):
        total, h = 0, first
        while total < c:
            total += (h - 1) % 12 + 1
            h += 1
        count += total == c
    return count


def check(c=18):
    count = 0
    for home in range(7 * 60 + 45, 20 * 60, 60):
        t, calls = home, 0
        while calls <= c:
            t += 1
            if t % 60 == 0:
                calls += (t // 60 - 1) % 12 + 1
            elif t % 60 == 25 and calls == c:
                count += 1
    return count

