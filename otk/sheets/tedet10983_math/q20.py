"""ข้อ 20 — 189 digits, 20 of them 8, and 98 pauses.

``check`` counts the digits by place; n is the last number."""
PARAMS = {'n': 99}
ANSWER = 972
VARIANTS = [{'n': 89}]


def solve(n=99):
    return sum(4 * len(str(k)) + str(k).count('8') for k in range(1, n + 1)) + 2 * (n - 1)


def check(n=99):
    seconds = -2
    for k in range(1, n + 1):
        seconds += 2
        while k:
            k, d = divmod(k, 10)
            seconds += 5 if d == 8 else 4
    return seconds

