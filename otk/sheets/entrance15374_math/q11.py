"""ข้อ 11 — 350 take at least one subject, so those with maths but not English are 350 − 240 = 110.

``check`` tries every number who take both."""
PARAMS = {'n': 400, 'm': 225, 'e': 240, 'neither': 50}
ANSWER = 110
VARIANTS = [{'neither': 40}, {'e': 200, 'neither': 60}]


def solve(n=400, m=225, e=240, neither=50):
    return n - neither - e


def check(n=400, m=225, e=240, neither=50):
    (both,) = [b for b in range(min(m, e) + 1) if m + e - b + neither == n]
    return m - both
