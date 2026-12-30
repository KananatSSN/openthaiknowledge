"""ข้อ 27 — 4 · 10 + 7.

``check`` builds the numbers by hundreds; e is the 278,227."""
PARAMS = {'e': 278227}
ANSWER = 47
VARIANTS = [{'e': 278335}]


def solve(e=278227):
    return sum(n // 10 % 10 == n // 100 % 10 for n in range(277836, e))


def check(e=278227):
    count = 0
    for head in range(277, e // 1000 + 1):
        for d in range(10):
            for last in range(10):
                count += 277835 < head * 1000 + 110 * d + last < e
    return count

