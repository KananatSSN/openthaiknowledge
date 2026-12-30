"""ข้อ 20 — Six terms add to 0, so the first four remain.

``check`` builds the sequence; n is the 100."""
PARAMS = {'n': 100}
ANSWER = 10
VARIANTS = [{'n': 50}]


def solve(n=100):
    return sum((2, 6, 4, -2, -6, -4)[:n % 6])


def check(n=100):
    t = [2, 6]
    while len(t) < n:
        t.append(t[-1] - t[-2])
    return sum(t)

