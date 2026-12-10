"""ข้อ 7 — 2717 leaves 2 on dividing by n, 1 by n − 1 and 0 by n − 2: n = 15 (2717 = 13 × 209).

The answer is the first number of thieves. ``check`` tests every n from 8 to 19."""

PARAMS = {'coins': 2717, 'lo': 7, 'hi': 20}
ANSWER = 15
VARIANTS = [{'coins': 5447}, {'coins': 8177}, {'coins': 1093, 'hi': 30}]
NOTE = 'Variants add multiples of 2730 = ค.ร.น.(15, 14, 13) or use another count with one solution.'


def solve(coins=2717, lo=7, hi=20):
    out = [n for n in range(lo + 1, hi) if coins % n == 2 and coins % (n - 1) == 1 and coins % (n - 2) == 0]
    return out[0] if len(out) == 1 else tuple(out)


def check(coins=2717, lo=7, hi=20):
    out = []
    for n in range(lo + 1, hi):
        r = [coins - (coins // m) * m for m in (n, n - 1, n - 2)]
        if r == [2, 1, 0]:
            out.append(n)
    return out[0] if len(out) == 1 else tuple(out)
