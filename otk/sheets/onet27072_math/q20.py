"""ข้อ 20 — 16200 − 15000 = 1200 are 12 envelopes of 100: 12/32 = 3/8.

``check`` fills the envelopes; s is the 16200."""
PARAMS = {'s': 16200}
ANSWER = 0.375
TOL = 1e-09
VARIANTS = [{'s': 17000}]


def solve(s=16200):
    n = (s - 15000) // 100
    return n / (n + 20)


def check(s=16200):
    box = [1000] * 10 + [500] * 10
    while sum(box) < s:
        box.append(100)
    return box.count(100) / len(box)

