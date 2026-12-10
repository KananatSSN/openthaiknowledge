"""ข้อ 13 — at most 240 km in 3 hours takes the dial from 35953 to at most 36193; the largest palindrome there is 36163, so the train ran
210 km.

The answer is the distance run. The tutor prints the dial reading 36163; the stem asks for the distance. ``check`` steps the dial."""

PARAMS = {'start': 35953, 'hours': 3, 'vmax': 80}
ANSWER = 210
VARIANTS = [{'vmax': 60}, {'start': 12321}, {'hours': 2, 'start': 45654}]
NOTE = "The tutor's printed 36163 is the dial reading; the distance run is 210 km."


def solve(start=35953, hours=3, vmax=80):
    top = start + hours * vmax
    s = str(top)
    n = len(s)
    half = int(s[:(n + 1) // 2])
    while True:
        h = str(half)
        cand = int(h + h[:n // 2][::-1])
        if start < cand <= top:
            return cand - start
        half -= 1
        if half <= 0:
            return None


def check(start=35953, hours=3, vmax=80):
    best = None
    for x in range(start + 1, start + hours * vmax + 1):
        if str(x) == str(x)[::-1]:
            best = x - start
    return best
