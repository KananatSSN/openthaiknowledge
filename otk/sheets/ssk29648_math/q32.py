"""ข้อ 1.32 — of 720 votes: Jojo leads Daonuea by 5% = 36 (not 5), Jinny (15%, 108) trails Japan (144) by 36, and the boys are 36 for Japan
and 63 for Jojo: option 3.

The answer is the option. ``check`` counts voters."""

from fractions import Fraction

PARAMS = {'n': 720, 'pct': (30, 35, 20)}
ANSWER = 3
VARIANTS = [{'n': 1440}, {'pct': (30, 35, 15)}, {'n': 360}]


def solve(n=720, pct=(30, 35, 20)):
    dn, jj, jp = (Fraction(n * p, 100) for p in pct)
    gi = n - dn - jj - jp
    s1 = jj - dn == 5
    s2 = jp - gi == 36
    s3 = jp / 4 == 36 and jj / 4 == 63
    return {(True, True, False): 1, (True, False, True): 2, (False, True, True): 3, (True, True, True): 4}.get((s1, s2, s3), 0)


def check(n=720, pct=(30, 35, 20)):
    votes = ["d"] * (n * pct[0] // 100) + ["j"] * (n * pct[1] // 100) + ["p"] * (n * pct[2] // 100)
    votes += ["g"] * (n - len(votes))
    c = {k: votes.count(k) for k in "djpg"}
    s1 = c["j"] - c["d"] == 5
    s2 = c["p"] - c["g"] == 36
    s3 = c["p"] - c["p"] * 3 // 4 == 36 and c["j"] - c["j"] * 3 // 4 == 63
    return {(True, True, False): 1, (True, False, True): 2, (False, True, True): 3, (True, True, True): 4}.get((s1, s2, s3), 0)
