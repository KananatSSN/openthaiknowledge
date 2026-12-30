"""ข้อ 4 — Multiples of 10 (256) and of 6 (427), less those of 30 (85): 598.

``check`` builds the sets; N is 2563."""
PARAMS = {'N': 2563}
ANSWER = 598
VARIANTS = [{'N': 1000}]


def solve(N=2563):
    return N // 10 + N // 6 - N // 30


def check(N=2563):
    two, five, six, three = (set(range(k, N + 1, k)) for k in (2, 5, 6, 3))
    return len(two & five | six & three)
