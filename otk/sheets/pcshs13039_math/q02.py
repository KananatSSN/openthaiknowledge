"""ข้อ 1.2 — the two-digit numbers add to 4905, which is 124110 in base five (option 1).

The answer is the base-five digits. ``solve`` adds by the series formula and divides repeatedly; ``check`` adds one by one and
uses descending powers."""

PARAMS = {'base': 5, 'lo': 10, 'hi': 99}
ANSWER = "124110"
VARIANTS = [{'base': 7}, {'hi': 999, 'lo': 100}, {'base': 3}]


def solve(base=5, lo=10, hi=99):
    A = (lo + hi) * (hi - lo + 1) // 2
    out = ""
    while A:
        out = str(A % base) + out
        A //= base
    return out


def check(base=5, lo=10, hi=99):
    A = sum(range(lo, hi + 1))
    p = 1
    while p * base <= A:
        p *= base
    out = ""
    while p:
        out += str(A // p)
        A %= p
        p //= base
    return out
