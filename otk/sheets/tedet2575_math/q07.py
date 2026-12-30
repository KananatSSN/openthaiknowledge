"""ข้อ 7 — The 64th number is 63 = 333 in base 4, written with 6 for 3.

``check`` writes the numbers in order; n is the 64."""
PARAMS = {'n': 64}
ANSWER = 666
VARIANTS = [{'n': 40}]


def solve(n=64):
    m = n - 1
    return int(''.join('0126'[m // 4 ** k % 4] for k in (2, 1, 0)))


def check(n=64):
    out = [v for v in range(10000) if set(str(v)) <= set('0126')]
    return out[n - 1]

