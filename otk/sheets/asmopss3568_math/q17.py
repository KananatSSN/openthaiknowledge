"""ข้อ 17 — p is true (x = ±1), q is true (1/2 < x < 1), r is false (2 + 4 = 6) and s is true: |10·1 − 5·0 + 2·0| = 10.

``check`` finds the truth values by calculation."""
from math import log, sqrt

PARAMS = {'rhs': 5}                             # right side in r
ANSWER = 10
VARIANTS = [{'rhs': 6}]


def solve(rhs=5):
    p, q, r, s = True, True, rhs == 6, True
    return abs(10 * (not p or q) - 5 * (r == s) + 2 * (not p and r))


def check(rhs=5):
    roots = [(10 + e * sqrt(64)) / 6 for e in (1, -1)]          # 3·t² − 10t + 3 = 0, t = 3ˣ
    p = all(abs(log(t, 3) - round(log(t, 3))) < 1e-9 for t in roots)
    q = any(log(0.5) / log(k / 100) > 1 for k in range(1, 100))
    r = abs(log(log(81, 3), 2) + log(25) / log(sqrt(5)) - rhs) < 1e-9
    s = all((k > 100 and log((k - 100) / 100) / log(0.5) > log(3) / log(0.5)) == (100 < k < 400) for k in range(1, 900) if k != 400)
    imp, same, last = int((not p) or q), int(r is s), int((not p) and r)
    return abs(10 * imp - 5 * same + 2 * last)
