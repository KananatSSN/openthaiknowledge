"""ข้อ 2 — เบน 8 and บอส 10 make 18; the mother is twice that, 36.

The answer is m × (a + (a + d)). ``check`` adds the sum m times."""

PARAMS = {'a': 8, 'd': 2, 'm': 2}
ANSWER = 36
VARIANTS = [{'a': 9}, {'d': 4}, {'a': 5, 'd': 3, 'm': 3}]


def solve(a=8, d=2, m=2):
    return m * (a + a + d)


def check(a=8, d=2, m=2):
    s = a + (a + d)
    t = 0
    for _ in range(m):
        t += s
    return t
