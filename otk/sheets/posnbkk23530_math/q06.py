"""ข้อ 6 — n² = 11(10000x + 400 + y); trying x and y leaves only 774400 = 880².

The answer is the tuple of n with n² of the form xx·mid·yy (mid = 44). ``solve`` tries x and y; ``check`` tries n."""

PARAMS = {'mid': 44}
ANSWER = (880,)
VARIANTS = [{'mid': 0}, {'mid': 22}, {'mid': 33}]


def solve(mid=44):
    import math
    out = []
    for x in range(1, 10):
        for y in range(10):
            v = 110000 * x + 100 * mid + 11 * y
            r = math.isqrt(v)
            if r * r == v:
                out.append(r)
    return tuple(sorted(out))


def check(mid=44):
    out = []
    for n in range(317, 1000):
        s = str(n * n)
        if len(s) == 6 and s[0] == s[1] != "0" and s[2:4] == str(mid).rjust(2, "0") and s[4] == s[5]:
            out.append(n)
    return tuple(out)
