"""ข้อ 34 — a is the mean, 10; in order 3, 5, 6, 7, 10, 15, 16, 20 the middle is 8.5.

``check`` scans for the best a and takes the middle by counting."""
PARAMS = {'last': 10}
ANSWER = 8.5
VARIANTS = [{'last': 2}, {'last': 26}]
_DATA = (2, 2, 6, 12, 12, 20, 16)


def solve(last=10):
    a = (sum(_DATA) + last) / 8
    s = sorted((5, a, 2 * a, 6, 3, 7, 15, 16))
    return (s[3] + s[4]) / 2


def check(last=10):
    a = min((k / 8 for k in range(400)), key=lambda v: sum((x - v) ** 2 for x in (*_DATA, last)))
    s = [5, a, 2 * a, 6, 3, 7, 15, 16]
    low = max(x for x in s if sum(y < x for y in s) <= 3)
    high = min(x for x in s if sum(y > x for y in s) <= 3)
    return (low + high) / 2
