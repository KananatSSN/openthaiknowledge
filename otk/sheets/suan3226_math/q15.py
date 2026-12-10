"""ข้อ 15 — odd places count 1, 2, 3, … and even places are 1: the 20th term is 1.

The answer is the term. ``check`` builds the list."""

PARAMS = {'n': 20}
ANSWER = 1
VARIANTS = [{'n': 19}, {'n': 39}, {'n': 7}]


def solve(n=20):
    return 1 if n % 2 == 0 else (n + 1) // 2


def check(n=20):
    s = []
    k = 1
    while len(s) < n:
        s += [k, 1]
        k += 1
    return s[n - 1]
