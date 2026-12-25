"""ข้อ 22 — physics and English only: 40 − 12 − 20 = 8; mathematics and English only: 33 − 10 − 5 − 8 = 10; mathematics only: 50 − 20 − 10 = 20;
none: 20. Both statements are wrong.

``none`` and ``only`` are the claims in hundredths. The answer is (ก, ข). ``check`` tries the regions."""
PARAMS = {'none': 15, 'only': 40}
ANSWER = (False, False)
VARIANTS = [{'none': 20}, {'only': 20}, {'none': 20, 'only': 20}]


def solve(none, only):
    pe = 40 - 12 - 20
    me = 33 - 10 - 5 - pe
    m = 50 - 20 - me
    return 100 - (40 + 10 + me + m) == none, m == only


def check(none, only):
    out = [(100 - m - me - pe - 12 - 10 - 15 - 5, m) for m in range(51) for me in range(34) for pe in range(41)
           if m + me + 15 + 5 == 50 and 12 + pe + 15 + 5 == 40 and 10 + me + pe + 5 == 33]
    assert len(out) == 1
    return out[0][0] == none, out[0][1] == only
