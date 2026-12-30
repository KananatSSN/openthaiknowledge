"""ข้อ 15 — The divisors are 1, 3, 673, 2019, and P < 0 between 1 and 3 (one number, 2) and between 673 and 2019 (1345): 1346.

``check`` multiplies the signs for every number; n is the 2019."""
PARAMS = {'n': 2019}
ANSWER = 1346
VARIANTS = [{'n': 2021}]


def solve(n=2019):
    d = [k for k in range(1, n + 1) if n % k == 0]
    assert len(d) == 4
    return d[1] - d[0] - 1 + d[3] - d[2] - 1


def check(n=2019):
    d = [k for k in range(1, n + 1) if n % k == 0]
    count = 0
    for x in range(1, n + 5):
        value = 1
        for k in d:
            value *= x - k
        count += value < 0
    return count
